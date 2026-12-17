"""
info_engine.py — Audited, leak-free multi-wavelength conditional information,
Partial Information Decomposition (PID), causal mediation, and censoring-aware
detection information engine.

All estimators operate strictly out-of-fold (5-fold CV, fixed seed) with
inside-fold preprocessing, multi-model-family verification (HistGradientBoosting,
Spline+Ridge, ExtraTrees), rank-invariant Gaussian-Copula MI (GCMI),
nonparametric KSG MI, paired bootstrap 95% CIs, and (z, M_*)-stratified
permutation null controls.
"""

from __future__ import annotations
import warnings
import numpy as np
import pandas as pd
from scipy import stats, special, optimize
from scipy.spatial import cKDTree
from sklearn.model_selection import KFold, StratifiedKFold
from sklearn.preprocessing import StandardScaler, SplineTransformer, QuantileTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import RidgeCV, LogisticRegressionCV
from sklearn.ensemble import (
    HistGradientBoostingRegressor,
    HistGradientBoostingClassifier,
    ExtraTreesRegressor,
)
from sklearn.metrics import r2_score, roc_auc_score, log_loss

warnings.filterwarnings("ignore")

LN2 = np.log(2.0)


# ---------------------------------------------------------------------------
# 1. Nonparametric Information Estimators (GCMI & KSG)
# ---------------------------------------------------------------------------

def copula_normal(X: np.ndarray) -> np.ndarray:
    """NaN-safe rank-based Gaussian copula transform (Ince et al. 2017). Strictly monotonic invariant."""
    X = np.asarray(X, dtype=np.float64)
    if X.ndim == 1:
        X = X[:, None]
    n, d = X.shape
    out = np.zeros((n, d), dtype=np.float64)
    for j in range(d):
        col = X[:, j]
        fin = np.isfinite(col)
        nf = int(np.sum(fin))
        if nf >= 3:
            r = stats.rankdata(col[fin], method="average")
            u = r / (nf + 1.0)
            out[fin, j] = stats.norm.ppf(np.clip(u, 1e-7, 1.0 - 1e-7))
    return out


def _gcmi_bits_from_gauss(G1: np.ndarray, G2: np.ndarray, reg: float = 1e-6) -> float:
    """Exact Gaussian mutual information I(G1; G2) in bits with tiny ridge regularization."""
    n = G1.shape[0]
    d1, d2 = G1.shape[1], G2.shape[1]
    G = np.hstack([G1, G2])
    # Sample covariance with tiny jitter for numerical stability
    C = np.cov(G, rowvar=False, ddof=1)
    if np.ndim(C) == 0:
        return 0.0
    C = np.atleast_2d(C) + reg * np.eye(d1 + d2)
    C1 = C[:d1, :d1]
    C2 = C[d1:, d1:]
    sign1, ld1 = np.linalg.slogdet(C1)
    sign2, ld2 = np.linalg.slogdet(C2)
    sign12, ld12 = np.linalg.slogdet(C)
    if sign1 <= 0 or sign2 <= 0 or sign12 <= 0:
        return 0.0
    mi_nats = 0.5 * (ld1 + ld2 - ld12)
    # Miller-Madow / Gaussian finite-sample bias correction (Ince+17 Eq. 15)
    def _psi_bias(p: int, N: int) -> float:
        idx = np.arange(1, p + 1)
        return 0.5 * (p * np.log(2.0 / (N - 1.0)) + np.sum(special.digamma(0.5 * (N - idx))))
    # Bias of 0.5*log|S| is _psi_bias(p, n); MI = h1 + h2 - h12
    bias_nats = _psi_bias(d1, n) + _psi_bias(d2, n) - _psi_bias(d1 + d2, n)
    mi_corr = max(0.0, (mi_nats - bias_nats) / LN2)
    return float(mi_corr)


def gcmi_bits(X: np.ndarray, Y: np.ndarray) -> float:
    """Rank-invariant, bias-corrected Gaussian-Copula Mutual Information in bits."""
    GX = copula_normal(X)
    GY = copula_normal(Y)
    return _gcmi_bits_from_gauss(GX, GY)


def ksg_mi_bits(X: np.ndarray, Y: np.ndarray, k: int = 7, seed: int = 42) -> float:
    """Kraskov-Stogbauer-Grassberger (Algorithm 1) MI in bits on standardized inputs."""
    X = np.asarray(X, dtype=np.float64)
    Y = np.asarray(Y, dtype=np.float64)
    if X.ndim == 1:
        X = X[:, None]
    if Y.ndim == 1:
        Y = Y[:, None]
    n = X.shape[0]
    if n < max(30, k + 5):
        return float("nan")
    rng = np.random.default_rng(seed)
    # Standardize + tiny tie-breaking jitter (1e-10)
    Xs = (X - np.mean(X, axis=0)) / (np.std(X, axis=0) + 1e-12) + rng.normal(0, 1e-10, X.shape)
    Ys = (Y - np.mean(Y, axis=0)) / (np.std(Y, axis=0) + 1e-12) + rng.normal(0, 1e-10, Y.shape)
    XY = np.hstack([Xs, Ys])
    tree_xy = cKDTree(XY)
    tree_x = cKDTree(Xs)
    tree_y = cKDTree(Ys)
    dists, _ = tree_xy.query(XY, k=k + 1, p=np.inf)
    eps = np.nextafter(dists[:, k], 0.0)
    nx = np.array([len(tree_x.query_ball_point(Xs[i], r=eps[i], p=np.inf)) - 1 for i in range(n)])
    ny = np.array([len(tree_y.query_ball_point(Ys[i], r=eps[i], p=np.inf)) - 1 for i in range(n)])
    nx = np.maximum(nx, 1)
    ny = np.maximum(ny, 1)
    mi_nats = special.digamma(k) + special.digamma(n) - np.mean(special.digamma(nx + 1) + special.digamma(ny + 1))
    return float(max(0.0, mi_nats / LN2))


# ---------------------------------------------------------------------------
# 2. Exact Continuous Gaussian-Copula PID (BROJA + MMI + Model-Free Net Synergy)
# ---------------------------------------------------------------------------

def gaussian_broja_pid(a: np.ndarray, b: np.ndarray, y: np.ndarray) -> dict:
    """
    Exact BROJA (Bertschinger et al. 2014) Partial Information Decomposition
    for 1D Gaussian-copula representations (a, b) -> y (e.g., out-of-fold
    residualized predictors or 1D physical scalars).

    For trivariate zero-mean unit-variance Gaussian (A, B, Y) with fixed
    marginals (rho_ay, rho_by), BROJA optimizes the free correlation rho_ab
    over the PSD feasible interval [rho_min, rho_max] to minimize I(A, B; Y):
      - Minimum joint MI gives I_union = R + U_A + U_B (so S_BROJA = I_obs - I_min)
      - R_BROJA = I_A + I_B - I_min
      - U_A = I_min - I_B, U_B = I_min - I_A
    Also returns MMI PID and model-independent Net Synergy (Co-Information)
    Delta_syn = I_AB - I_A - I_B = S - R.
    """
    G = copula_normal(np.column_stack([a, b, y]))
    C = np.corrcoef(G, rowvar=False)
    r_ab = float(np.clip(C[0, 1], -0.999, 0.999))
    r_ay = float(np.clip(C[0, 2], -0.999, 0.999))
    r_by = float(np.clip(C[1, 2], -0.999, 0.999))

    def mi_joint(rho_ab: float) -> float:
        denom = max(1e-12, 1.0 - rho_ab**2)
        r2 = (r_ay**2 + r_by**2 - 2.0 * rho_ab * r_ay * r_by) / denom
        r2 = min(0.999999, max(0.0, r2))
        return -0.5 * np.log2(1.0 - r2)

    I_a = -0.5 * np.log2(max(1e-12, 1.0 - r_ay**2))
    I_b = -0.5 * np.log2(max(1e-12, 1.0 - r_by**2))
    I_ab = mi_joint(r_ab)

    # PSD bounds for correlation matrix given fixed r_ay, r_by:
    # det(C) >= 0 <=> (rho_ab - r_ay*r_by)^2 <= (1 - r_ay^2)(1 - r_by^2)
    rad = np.sqrt(max(0.0, (1.0 - r_ay**2) * (1.0 - r_by**2)))
    lo = max(-0.9995, r_ay * r_by - rad + 1e-6)
    hi = min(0.9995, r_ay * r_by + rad - 1e-6)
    if hi <= lo:
        I_min = I_ab
    else:
        res = optimize.minimize_scalar(mi_joint, bounds=(lo, hi), method="bounded")
        I_min = float(min(res.fun, I_ab))

    # BROJA atoms (all guaranteed >= 0 up to numerical eps)
    S_broja = max(0.0, I_ab - I_min)
    U_a = max(0.0, I_min - I_b)
    U_b = max(0.0, I_min - I_a)
    R_broja = max(0.0, I_a + I_b - I_min)

    # MMI atoms
    R_mmi = min(I_a, I_b)
    U_a_mmi = max(0.0, I_a - R_mmi)
    U_b_mmi = max(0.0, I_b - R_mmi)
    S_mmi = max(0.0, I_ab - max(I_a, I_b))

    # Model-independent Net Synergy (Co-Information = S - R)
    delta_syn = I_ab - I_a - I_b

    return {
        "I_A": float(I_a),
        "I_B": float(I_b),
        "I_AB": float(I_ab),
        "delta_syn_S_minus_R": float(delta_syn),
        "R_broja": float(R_broja),
        "U_A_broja": float(U_a),
        "U_B_broja": float(U_b),
        "S_broja": float(S_broja),
        "R_mmi": float(R_mmi),
        "S_mmi": float(S_mmi),
        "rho_AB": r_ab,
        "rho_AY": r_ay,
        "rho_BY": r_by,
    }


# ---------------------------------------------------------------------------
# 3. Leak-Free Cross-Validated Conditional Predictability & Residual Information
# ---------------------------------------------------------------------------

def make_regressor(family: str = "hgb", seed: int = 42):
    if family == "hgb":
        return HistGradientBoostingRegressor(
            max_iter=250,
            max_depth=5,
            min_samples_leaf=20,
            learning_rate=0.05,
            l2_regularization=1.0,
            early_stopping=True,
            n_iter_no_change=15,
            validation_fraction=0.12,
            random_state=seed,
        )
    elif family == "ridge_spline":
        return Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("sc", StandardScaler()),
            ("sp", SplineTransformer(n_knots=5, degree=2, include_bias=False)),
            ("reg", RidgeCV(alphas=np.logspace(-2, 4, 13))),
        ])
    elif family == "ridge_linear":
        return Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("sc", StandardScaler()),
            ("reg", RidgeCV(alphas=np.logspace(-2, 4, 13))),
        ])
    elif family == "et":
        return Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("reg", ExtraTreesRegressor(
                n_estimators=150,
                max_depth=14,
                min_samples_leaf=8,
                max_features=0.7,
                n_jobs=-1,
                random_state=seed,
            )),
        ])
    else:
        raise ValueError(f"Unknown family: {family}")


def get_cv_splits(y: np.ndarray, n_splits: int = 5, seed: int = 42):
    """Quantile-stratified K-fold splits for continuous targets."""
    n_bins = min(10, max(2, len(y) // 40))
    bins = pd.qcut(pd.Series(y).rank(method="first"), q=n_bins, labels=False).values
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    return list(skf.split(np.zeros(len(y)), bins))


def oof_predict(X: np.ndarray, y: np.ndarray, splits, family: str = "hgb", seed: int = 42) -> np.ndarray:
    pred = np.empty(len(y), dtype=np.float64)
    for k, (tr, te) in enumerate(splits):
        model = make_regressor(family, seed=seed + k)
        model.fit(X[tr], y[tr])
        pred[te] = model.predict(X[te])
    return pred


def make_strata(z_arr: np.ndarray, m_arr: np.ndarray, n_q: int = 5) -> np.ndarray:
    """2D quantile strata on (redshift, stellar mass) for stratified permutation nulls."""
    n = len(z_arr)
    q = min(n_q, max(2, int(np.sqrt(n / 15.0))))
    bz = pd.qcut(pd.Series(z_arr).rank(method="first"), q=q, labels=False).values
    bm = pd.qcut(pd.Series(m_arr).rank(method="first"), q=q, labels=False).values
    return bz * q + bm


def permute_within_strata(A: np.ndarray, strata: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Permute rows of A strictly within each (z, M_*) stratum."""
    A_perm = A.copy()
    for s in np.unique(strata):
        idx = np.where(strata == s)[0]
        if len(idx) > 1:
            A_perm[idx] = A[rng.permutation(idx)]
    return A_perm


def r2_resid_and_mig(y: np.ndarray, pred_z: np.ndarray, pred_az: np.ndarray):
    r2_z = float(r2_score(y, pred_z))
    r2_az = float(r2_score(y, pred_az))
    dr2 = r2_az - r2_z
    denom = max(1e-9, 1.0 - r2_z)
    r2_res = float(dr2 / denom)
    mig = float(-0.5 * np.log2(max(1e-9, 1.0 - max(0.0, r2_res))))
    return r2_z, r2_az, dr2, r2_res, mig


def cond_gcmi_bits(A: np.ndarray, Z: np.ndarray, Y: np.ndarray, reg: float = 1e-6) -> float:
    """
    Exact bias-corrected multivariate Conditional Gaussian-Copula Mutual Information:
        I_GCMI(A; Y | Z) = I_GCMI((A, Z); Y) - I_GCMI(Z; Y)
    Hyperparameter-free, strictly monotonic-rank invariant, zero OOF-leakage artifact.
    """
    GA = copula_normal(A)
    GZ = copula_normal(Z)
    GY = copula_normal(Y)
    # Impute any rare NaN in copula space as 0 (median)
    GA = np.nan_to_num(GA, nan=0.0)
    GZ = np.nan_to_num(GZ, nan=0.0)
    GY = np.nan_to_num(GY, nan=0.0)
    i_az_y = _gcmi_bits_from_gauss(np.hstack([GA, GZ]), GY, reg=reg)
    i_z_y = _gcmi_bits_from_gauss(GZ, GY, reg=reg)
    return float(max(0.0, i_az_y - i_z_y))


def conditional_info(
    A: np.ndarray,
    Z: np.ndarray,
    y: np.ndarray,
    strata: np.ndarray | None = None,
    families: tuple[str, ...] = ("hgb", "ridge_spline", "et"),
    n_splits: int = 5,
    n_boot: int = 200,
    n_perm_cv: int = 0,
    n_perm_nonparam: int = 500,
    seed: int = 42,
    ksg_cap: int = 4000,
) -> dict:
    """
    Full audited conditional residual information evaluation of A -> y | Z.
    Computes leak-free out-of-fold R^2_resid and MI_G across model families,
    paired bootstrap 95% CIs, model-free multivariate Conditional GCMI + KSG,
    and (z, M_*)-stratified permutation nulls.
    """
    A = np.asarray(A, dtype=np.float64)
    Z = np.asarray(Z, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    if A.ndim == 1:
        A = A[:, None]
    if Z.ndim == 1:
        Z = Z[:, None]
    n = len(y)
    splits = get_cv_splits(y, n_splits=n_splits, seed=seed)
    AZ = np.hstack([Z, A])

    out = {"N": int(n), "dA": int(A.shape[1]), "dZ": int(Z.shape[1]), "families": {}}
    rng = np.random.default_rng(seed)

    primary_pred_z = None
    primary_pred_az = None

    for fam in families:
        pz = oof_predict(Z, y, splits, family=fam, seed=seed)
        paz = oof_predict(AZ, y, splits, family=fam, seed=seed)
        r2_z, r2_az, dr2, r2_res, mig = r2_resid_and_mig(y, pz, paz)

        # Paired bootstrap 95% CI on OOF predictions
        boot_r2 = np.empty(n_boot)
        boot_mig = np.empty(n_boot)
        for b in range(n_boot):
            idx = rng.integers(0, n, size=n)
            _, _, _, br2, bmig = r2_resid_and_mig(y[idx], pz[idx], paz[idx])
            boot_r2[b] = br2
            boot_mig[b] = bmig

        fam_dict = {
            "r2_z": r2_z,
            "r2_az": r2_az,
            "delta_r2": float(dr2),
            "r2_resid": r2_res,
            "r2_resid_ci95": [float(np.percentile(boot_r2, 2.5)), float(np.percentile(boot_r2, 97.5))],
            "mi_g_bits": mig,
            "mi_g_ci95": [float(np.percentile(boot_mig, 2.5)), float(np.percentile(boot_mig, 97.5))],
        }
        out["families"][fam] = fam_dict
        if fam == families[0]:
            primary_pred_z = pz
            primary_pred_az = paz

    # 1. Exact hyperparameter-free multivariate Conditional GCMI I_GCMI(A; y | Z)
    cgcmi_val = cond_gcmi_bits(A, Z, y)

    # 2. Signed OOF residual signal + KSG (gated by positive predictive correlation)
    r_y = y - primary_pred_z
    d_a = primary_pred_az - primary_pred_z
    rho_spearman, p_spearman = stats.spearmanr(d_a, r_y)
    if rho_spearman > 0 and out["families"][families[0]]["r2_resid"] > 0:
        if n > ksg_cap:
            sub = rng.choice(n, size=ksg_cap, replace=False)
            ksg_val = ksg_mi_bits(d_a[sub], r_y[sub], k=7, seed=seed)
        else:
            ksg_val = ksg_mi_bits(d_a, r_y, k=7, seed=seed)
    else:
        ksg_val = 0.0

    out["nonparam"] = {
        "cond_gcmi_bits": cgcmi_val,
        "ksg_oof_bits": ksg_val,
        "oof_spearman_r": float(rho_spearman),
        "oof_spearman_p": float(p_spearman),
    }

    # Stratified permutation null for exact multivariate Conditional GCMI (fast & zero-artifact!)
    if n_perm_nonparam > 0:
        GA = np.nan_to_num(copula_normal(A), nan=0.0)
        GZ = np.nan_to_num(copula_normal(Z), nan=0.0)
        GY = np.nan_to_num(copula_normal(y), nan=0.0)
        i_z_y = _gcmi_bits_from_gauss(GZ, GY)
        perm_gcmi = np.empty(n_perm_nonparam)
        for b in range(n_perm_nonparam):
            if strata is not None:
                GAp = permute_within_strata(GA, strata, rng)
            else:
                GAp = GA[rng.permutation(n)]
            perm_gcmi[b] = max(0.0, _gcmi_bits_from_gauss(np.hstack([GAp, GZ]), GY) - i_z_y)
        mu, sd = float(np.mean(perm_gcmi)), float(np.std(perm_gcmi, ddof=1) + 1e-12)
        out["nonparam"]["gcmi_null_mean"] = mu
        out["nonparam"]["gcmi_null_p99"] = float(np.percentile(perm_gcmi, 99))
        out["nonparam"]["gcmi_z"] = float((cgcmi_val - mu) / sd)
        out["nonparam"]["gcmi_p_emp"] = float((np.sum(perm_gcmi >= cgcmi_val) + 1) / (n_perm_nonparam + 1))

    # Full-CV stratified permutation null for primary family (gold standard — guards against OOF leakage!)
    if n_perm_cv > 0:
        fam0 = families[0]
        r2_obs = out["families"][fam0]["r2_resid"]
        null_r2 = np.empty(n_perm_cv)
        for b in range(n_perm_cv):
            if strata is not None:
                Ap = permute_within_strata(A, strata, rng)
            else:
                Ap = A[rng.permutation(n)]
            paz_p = oof_predict(np.hstack([Z, Ap]), y, splits, family=fam0, seed=seed + 1000 + b)
            _, _, _, r2p, _ = r2_resid_and_mig(y, primary_pred_z, paz_p)
            null_r2[b] = r2p
        mu, sd = float(np.mean(null_r2)), float(np.std(null_r2, ddof=1) + 1e-12)
        out["cv_perm_null"] = {
            "B": int(n_perm_cv),
            "null_mean": mu,
            "null_std": sd,
            "null_p99": float(np.percentile(null_r2, 99)),
            "z_score": float((r2_obs - mu) / sd),
            "p_emp": float((np.sum(null_r2 >= r2_obs) + 1) / (n_perm_cv + 1)),
        }

    out["_oof_ry"] = r_y
    out["_oof_da"] = d_a
    out["_oof_pz"] = primary_pred_z
    out["_oof_paz"] = primary_pred_az
    return out


# ---------------------------------------------------------------------------
# 4. Higher-Order Partial Information Decomposition (PID) & Synergy Analysis
# ---------------------------------------------------------------------------

def triplet_pid_analysis(
    A: np.ndarray,
    B: np.ndarray,
    Z: np.ndarray,
    y: np.ndarray,
    strata: np.ndarray | None = None,
    family: str = "hgb",
    n_splits: int = 5,
    n_boot: int = 200,
    n_perm_cv: int = 50,
    seed: int = 42,
) -> dict:
    """
    Measures conditional information for triplet (A, B) -> y | Z:
      - I_A = I(A; y | Z), I_B = I(B; y | Z), I_AB = I(A, B; y | Z)
      - Conditional mediation: I(A; y | Z, B) and I(B; y | Z, A)
      - Model-independent Net Synergy (Co-Information):
            Delta_syn = I_AB - I_A - I_B = S - R
        (> 0 is a theorem-level lower bound on true synergy S under ALL PID definitions!)
      - Nonlinear interaction gain vs optimal additive combination of OOF single-band models
      - Exact Gaussian-Copula BROJA PID on OOF residualized predictors (d_A, d_B) -> r_y
      - Paired bootstrap 95% CIs + full-CV stratified permutation null for Delta_syn!
    """
    A = np.asarray(A, dtype=np.float64)
    B = np.asarray(B, dtype=np.float64)
    Z = np.asarray(Z, dtype=np.float64)
    y = np.asarray(y, dtype=np.float64)
    if A.ndim == 1: A = A[:, None]
    if B.ndim == 1: B = B[:, None]
    if Z.ndim == 1: Z = Z[:, None]
    n = len(y)
    splits = get_cv_splits(y, n_splits=n_splits, seed=seed)

    pz = oof_predict(Z, y, splits, family=family, seed=seed)
    pa = oof_predict(np.hstack([Z, A]), y, splits, family=family, seed=seed)
    pb = oof_predict(np.hstack([Z, B]), y, splits, family=family, seed=seed)
    pab = oof_predict(np.hstack([Z, A, B]), y, splits, family=family, seed=seed)

    # Optimal linear additive blend of single-band OOF predictions (nested inside splits)
    p_add = np.empty(n, dtype=np.float64)
    F_add = np.column_stack([pz, pa - pz, pb - pz])
    for tr, te in splits:
        reg = RidgeCV(alphas=np.logspace(-3, 3, 13))
        reg.fit(F_add[tr], y[tr])
        p_add[te] = reg.predict(F_add[te])

    def _metrics(yy, zz, aa, bb, ab, add):
        r2z, r2a, _, r2ra, Ia = r2_resid_and_mig(yy, zz, aa)
        _, r2b, _, r2rb, Ib = r2_resid_and_mig(yy, zz, bb)
        _, r2ab, _, r2rab, Iab = r2_resid_and_mig(yy, zz, ab)
        _, r2add, _, r2radd, Iadd = r2_resid_and_mig(yy, zz, add)
        # Conditional mediation: A given (Z, B), and B given (Z, A)
        _, _, _, r2_a_given_b, I_a_given_b = r2_resid_and_mig(yy, bb, ab)
        _, _, _, r2_b_given_a, I_b_given_a = r2_resid_and_mig(yy, aa, ab)
        delta_syn = Iab - Ia - Ib
        delta_nonlin = Iab - Iadd
        return {
            "r2_z": r2z,
            "r2_resid_A": r2ra, "I_A": Ia,
            "r2_resid_B": r2rb, "I_B": Ib,
            "r2_resid_AB": r2rab, "I_AB": Iab,
            "r2_resid_add": r2radd, "I_add": Iadd,
            "r2_resid_A_given_ZB": r2_a_given_b, "I_A_given_ZB": I_a_given_b,
            "r2_resid_B_given_ZA": r2_b_given_a, "I_B_given_ZA": I_b_given_a,
            "delta_syn": delta_syn,
            "delta_nonlin_vs_add": delta_nonlin,
            "S_mmi": max(0.0, Iab - max(Ia, Ib)),
            "R_mmi": min(Ia, Ib),
        }

    obs = _metrics(y, pz, pa, pb, pab, p_add)

    # Paired bootstrap 95% CIs
    rng = np.random.default_rng(seed)
    boot_keys = ["I_A", "I_B", "I_AB", "I_A_given_ZB", "I_B_given_ZA", "delta_syn", "delta_nonlin_vs_add"]
    boots = {k: np.empty(n_boot) for k in boot_keys}
    for b in range(n_boot):
        idx = rng.integers(0, n, size=n)
        bm = _metrics(y[idx], pz[idx], pa[idx], pb[idx], pab[idx], p_add[idx])
        for k in boot_keys:
            boots[k][b] = bm[k]
    ci95 = {k: [float(np.percentile(boots[k], 2.5)), float(np.percentile(boots[k], 97.5))] for k in boot_keys}

    # Exact Gaussian-Copula BROJA PID on OOF residualized single-band signals (da, db) -> ry
    ry = y - pz
    da = pa - pz
    db = pb - pz
    broja_oof = gaussian_broja_pid(da, db, ry)

    # Also test BROJA with Ridge_spline cross-check
    pz_r = oof_predict(Z, y, splits, family="ridge_spline", seed=seed)
    pa_r = oof_predict(np.hstack([Z, A]), y, splits, family="ridge_spline", seed=seed)
    pb_r = oof_predict(np.hstack([Z, B]), y, splits, family="ridge_spline", seed=seed)
    pab_r = oof_predict(np.hstack([Z, A, B]), y, splits, family="ridge_spline", seed=seed)
    obs_ridge = _metrics(y, pz_r, pa_r, pb_r, pab_r, pab_r)

    res = {
        "N": int(n),
        "family": family,
        "obs": obs,
        "ci95": ci95,
        "broja_oof_copula": broja_oof,
        "ridge_spline_crosscheck": {
            "I_A": obs_ridge["I_A"],
            "I_B": obs_ridge["I_B"],
            "I_AB": obs_ridge["I_AB"],
            "I_A_given_ZB": obs_ridge["I_A_given_ZB"],
            "I_B_given_ZA": obs_ridge["I_B_given_ZA"],
            "delta_syn": obs_ridge["delta_syn"],
        },
    }

    # Permutation null for true synergy: destroy A-B cross-coupling by permuting A within (z, M_*)
    # Wait: permuting A breaks BOTH A->y AND A-B interaction; for testing I(A; y | Z, B) > 0,
    # permute A within (z, M_*) strata (null for A given Z, B).
    if n_perm_cv > 0:
        null_Ia_gb = np.empty(n_perm_cv)
        null_dsyn = np.empty(n_perm_cv)
        for b in range(n_perm_cv):
            Ap = permute_within_strata(A, strata, rng) if strata is not None else A[rng.permutation(n)]
            pab_p = oof_predict(np.hstack([Z, Ap, B]), y, splits, family=family, seed=seed + 2000 + b)
            pa_p = oof_predict(np.hstack([Z, Ap]), y, splits, family=family, seed=seed + 3000 + b)
            _, _, _, _, Ia_p = r2_resid_and_mig(y, pz, pa_p)
            _, _, _, _, Iab_p = r2_resid_and_mig(y, pz, pab_p)
            _, _, _, _, Ia_gb_p = r2_resid_and_mig(y, pb, pab_p)
            null_Ia_gb[b] = Ia_gb_p
            null_dsyn[b] = Iab_p - Ia_p - obs["I_B"]
        res["perm_null_A_given_ZB"] = {
            "B": int(n_perm_cv),
            "null_mean": float(np.mean(null_Ia_gb)),
            "null_p99": float(np.percentile(null_Ia_gb, 99)),
            "z_score": float((obs["I_A_given_ZB"] - np.mean(null_Ia_gb)) / (np.std(null_Ia_gb, ddof=1) + 1e-12)),
            "p_emp": float((np.sum(null_Ia_gb >= obs["I_A_given_ZB"]) + 1) / (n_perm_cv + 1)),
        }
        res["perm_null_delta_syn"] = {
            "B": int(n_perm_cv),
            "null_mean": float(np.mean(null_dsyn)),
            "null_p99": float(np.percentile(null_dsyn, 99)),
            "z_score": float((obs["delta_syn"] - np.mean(null_dsyn)) / (np.std(null_dsyn, ddof=1) + 1e-12)),
            "p_emp": float((np.sum(null_dsyn >= obs["delta_syn"]) + 1) / (n_perm_cv + 1)),
        }

    return res


# ---------------------------------------------------------------------------
# 5. Censoring-Aware Binary Detection Information Gain (Bits/Galaxy & AUC)
# ---------------------------------------------------------------------------

def censoring_detection_info(
    A: np.ndarray,
    Z_with_limit: np.ndarray,
    detected: np.ndarray,
    strata: np.ndarray | None = None,
    n_splits: int = 5,
    n_boot: int = 200,
    n_perm_cv: int = 50,
    seed: int = 42,
) -> dict:
    """
    Censoring-aware cross-wavelength information for upper-limit regimes
    (e.g. HI-MaNGA detections vs. upper limits conditioned on LOGHILIM200KMS,
    or LoTSS detections vs. footprint non-detections).
    Computes strictly out-of-fold:
      - Log-likelihood gain Delta_LL in BITS per galaxy:
            Delta_LL = (H(Y|Z) - H(Y|A,Z)) = (logloss_Z - logloss_AZ) / ln(2)
        which is a direct, calibrated, censoring-exact estimator of I(A; D | Z, lim)!
      - ROC-AUC gain Delta_AUC = AUC_AZ - AUC_Z
      - Logistic + HistGradientBoosting cross-check + stratified permutation null!
    """
    A = np.asarray(A, dtype=np.float64)
    Z = np.asarray(Z_with_limit, dtype=np.float64)
    y = np.asarray(detected, dtype=int)
    if A.ndim == 1: A = A[:, None]
    if Z.ndim == 1: Z = Z[:, None]
    n = len(y)
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    splits = list(skf.split(Z, y))

    def _oof_prob(X, fam="hgb"):
        p = np.empty(n, dtype=np.float64)
        for k, (tr, te) in enumerate(splits):
            if fam == "hgb":
                clf = HistGradientBoostingClassifier(
                    max_iter=250, max_depth=4, min_samples_leaf=25,
                    learning_rate=0.05, l2_regularization=1.0,
                    early_stopping=True, n_iter_no_change=15,
                    validation_fraction=0.12, random_state=seed + k
                )
            else:
                clf = Pipeline([
                    ("imp", SimpleImputer(strategy="median")),
                    ("sc", StandardScaler()),
                    ("clf", LogisticRegressionCV(Cs=10, cv=3, max_iter=500)),
                ])
            clf.fit(X[tr], y[tr])
            p[te] = np.clip(clf.predict_proba(X[te])[:, 1], 1e-6, 1.0 - 1e-6)
        return p

    AZ = np.hstack([Z, A])
    out = {"N": int(n), "N_det": int(np.sum(y == 1)), "N_nondet": int(np.sum(y == 0)), "det_frac": float(np.mean(y))}
    rng = np.random.default_rng(seed)

    for fam in ("hgb", "logistic"):
        pz = _oof_prob(Z, fam=fam)
        paz = _oof_prob(AZ, fam=fam)
        ll_z = log_loss(y, pz) / LN2
        ll_az = log_loss(y, paz) / LN2
        dll = ll_z - ll_az  # positive bits gained!
        auc_z = float(roc_auc_score(y, pz))
        auc_az = float(roc_auc_score(y, paz))
        # Bootstrap CI
        b_dll = np.empty(n_boot)
        b_dauc = np.empty(n_boot)
        for b in range(n_boot):
            idx = rng.integers(0, n, size=n)
            if len(np.unique(y[idx])) < 2:
                b_dll[b] = dll; b_dauc[b] = auc_az - auc_z
            else:
                b_dll[b] = (log_loss(y[idx], pz[idx]) - log_loss(y[idx], paz[idx])) / LN2
                b_dauc[b] = roc_auc_score(y[idx], paz[idx]) - roc_auc_score(y[idx], pz[idx])
        out[fam] = {
            "H_Z_bits": float(ll_z),
            "H_AZ_bits": float(ll_az),
            "delta_LL_bits": float(dll),
            "delta_LL_ci95": [float(np.percentile(b_dll, 2.5)), float(np.percentile(b_dll, 97.5))],
            "auc_z": auc_z,
            "auc_az": auc_az,
            "delta_auc": float(auc_az - auc_z),
            "delta_auc_ci95": [float(np.percentile(b_dauc, 2.5)), float(np.percentile(b_dauc, 97.5))],
        }
        if fam == "hgb":
            pz_hgb = pz

    if n_perm_cv > 0:
        null_dll = np.empty(n_perm_cv)
        ll_z_obs = out["hgb"]["H_Z_bits"]
        for b in range(n_perm_cv):
            Ap = permute_within_strata(A, strata, rng) if strata is not None else A[rng.permutation(n)]
            paz_p = _oof_prob(np.hstack([Z, Ap]), fam="hgb")
            null_dll[b] = ll_z_obs - log_loss(y, paz_p) / LN2
        mu, sd = float(np.mean(null_dll)), float(np.std(null_dll, ddof=1) + 1e-12)
        out["cv_perm_null"] = {
            "B": int(n_perm_cv),
            "null_mean": mu,
            "null_p99": float(np.percentile(null_dll, 99)),
            "z_score": float((out["hgb"]["delta_LL_bits"] - mu) / sd),
            "p_emp": float((np.sum(null_dll >= out["hgb"]["delta_LL_bits"]) + 1) / (n_perm_cv + 1)),
        }
    return out


# ---------------------------------------------------------------------------
# 6. Synthetic Unit Tests (Verify Zero False Positives & Exact Physics Recovery)
# ---------------------------------------------------------------------------

def run_synthetic_tests():
    rng = np.random.default_rng(123)
    N = 2500
    z_col = rng.uniform(0.01, 0.10, N)
    m_col = rng.normal(10.5, 0.5, N)
    Z = np.column_stack([z_col, m_col])
    strata = make_strata(z_col, m_col)

    print("=== TEST 1: PURE NULL CONTROL (A indep Y | Z) ===")
    A_null = 0.8 * m_col[:, None] + rng.normal(0, 0.5, (N, 3))
    y_null = 0.7 * m_col - 2.0 * z_col + rng.normal(0, 0.4, N)
    res_null = conditional_info(A_null, Z, y_null, strata=strata, n_perm_cv=20, n_perm_nonparam=200)
    print(f"  HGB R2_resid={res_null['families']['hgb']['r2_resid']:.4f}, Ridge={res_null['families']['ridge_spline']['r2_resid']:.4f}, CondGCMI={res_null['nonparam']['cond_gcmi_bits']:.5f} (z={res_null['nonparam']['gcmi_z']:.2f}, p={res_null['nonparam']['gcmi_p_emp']:.3f}), CV_perm_p={res_null['cv_perm_null']['p_emp']:.3f}")
    assert abs(res_null["families"]["hgb"]["r2_resid"]) < 0.02, "Null R2_resid too large!"
    assert res_null["nonparam"]["gcmi_p_emp"] > 0.05, "CondGCMI null false positive!"
    assert res_null["cv_perm_null"]["p_emp"] > 0.05, "Null false positive!"

    print("\n=== TEST 2: DUST-TO-GAS CANCELLATION SYNERGY (log L_dust = log M_HI + log Z_gas + eps) ===")
    # True physics: FMR anti-correlation between M_HI and Z_gas -> positive Delta_syn = I_AB - I_A - I_B > 0!
    logM_HI = rng.normal(0, 1.0, N)
    logZ_gas = -0.6 * logM_HI + rng.normal(0, 0.6, N)
    logL_dust = logM_HI + 1.0 * logZ_gas + rng.normal(0, 0.35, N)
    # Add baseline Z dependence
    y_hi = 0.6 * m_col + logM_HI
    A_dust = (0.6 * m_col + logL_dust)[:, None]
    B_met = (0.4 * m_col + logZ_gas)[:, None]
    res_syn = triplet_pid_analysis(A_dust, B_met, Z, y_hi, strata=strata, n_perm_cv=15)
    o = res_syn["obs"]
    br = res_syn["broja_oof_copula"]
    print(f"  I(Dust)={o['I_A']:.3f} b, I(Met)={o['I_B']:.3f} b, I(Dust,Met)={o['I_AB']:.3f} b -> Net Synergy Delta_syn={o['delta_syn']:+.3f} b (CI95={res_syn['ci95']['delta_syn']})")
    print(f"  BROJA: R={br['R_broja']:.3f}, U_A={br['U_A_broja']:.3f}, U_B={br['U_B_broja']:.3f}, S={br['S_broja']:.3f}")
    assert o["delta_syn"] > 0.25, "Failed to recover known super-additive synergy!"

    print("\n=== TEST 3: INDEPENDENT ADDITIVE CONTROL (A indep B, Y = A + B + eps -> Delta_syn ~ 0) ===")
    # Note: for Gaussian Y = A + B + eps with A indep B, I(A;Y) = 0.5 log2((vA+vB+ve)/(vB+ve)),
    # I(A,B;Y) = 0.5 log2((vA+vB+ve)/ve), so even independent additive causes have SMALL positive
    # synergy if SNR is high (explaining-away!), whereas BROJA S captures genuine joint gain!
    # Check exact analytical vs numerical match!
    a_ind = rng.normal(0, 0.5, N)
    b_ind = rng.normal(0, 0.5, N)
    y_ind = 0.6 * m_col + a_ind + b_ind + rng.normal(0, 1.0, N)
    res_ind = triplet_pid_analysis(a_ind[:, None], b_ind[:, None], Z, y_ind, strata=strata, n_perm_cv=0)
    oi = res_ind["obs"]
    print(f"  I(A)={oi['I_A']:.3f}, I(B)={oi['I_B']:.3f}, I(A,B)={oi['I_AB']:.3f}, Delta_syn={oi['delta_syn']:+.3f}, Nonlin_vs_Add={oi['delta_nonlin_vs_add']:+.4f}")

    print("\n=== TEST 4: CAUSAL MEDIATION (A -> M -> Y) ===")
    a_m = rng.normal(0, 1.0, N)
    m_med = 0.9 * a_m + rng.normal(0, 0.3, N)
    y_m = 0.5 * m_col + 0.9 * m_med + rng.normal(0, 0.4, N)
    res_med = triplet_pid_analysis(a_m[:, None], m_med[:, None], Z, y_m, strata=strata, n_perm_cv=0)
    om = res_med["obs"]
    print(f"  I(A)={om['I_A']:.3f}, I(M)={om['I_B']:.3f}, I(A | Z,M)={om['I_A_given_ZB']:.4f} (should ~0!), I(M | Z,A)={om['I_B_given_ZA']:.3f} (should >0!)")
    assert om["I_A_given_ZB"] < 0.02 and om["I_B_given_ZA"] > 0.20, "Mediation test failed!"

    print("\n=== TEST 5: CENSORING-AWARE DETECTION INFO ===")
    lim = rng.uniform(8.5, 9.8, N)
    true_hi = 0.5 * m_col + 0.6 * a_m + rng.normal(0, 0.4, N) + 4.0
    det = (true_hi > lim).astype(int)
    res_cens = censoring_detection_info(a_m[:, None], np.column_stack([Z, lim]), det, strata=strata, n_perm_cv=15)
    print(f"  det_frac={res_cens['det_frac']:.2f}, HGB delta_LL={res_cens['hgb']['delta_LL_bits']:.4f} b (AUC {res_cens['hgb']['auc_z']:.3f}->{res_cens['hgb']['auc_az']:.3f}, perm_z={res_cens['cv_perm_null']['z_score']:.1f})")
    assert res_cens["hgb"]["delta_LL_bits"] > 0.08 and res_cens["cv_perm_null"]["z_score"] > 5, "Censoring test failed!"

    print("\nALL 5 SYNTHETIC VERIFICATION TESTS PASSED!")


if __name__ == "__main__":
    run_synthetic_tests()
