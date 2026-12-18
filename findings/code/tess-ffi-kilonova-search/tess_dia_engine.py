"""
Production TESSCut Difference-Imaging & Kilonova Matched-Filter Engine (v4).
Calibrated, leak-free, with built-in null controls, live-pixel guards,
and 2D difference-image PSF localization vetting.
"""
import io, os, zipfile, time, requests
import numpy as np
from astropy.io import fits

# AT 2017gfo TESS-band (600-1000 nm) light-curve template (Villar et al. 2017, Mo et al. 2023)
AT2017GFO_T = np.array([0.0, 0.1, 0.3, 0.6, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0, 12.0])
AT2017GFO_M = np.array([99.0, -14.8, -15.65, -15.85, -15.75, -15.50, -15.20, -14.65, -14.20, -13.80, -13.45, -13.10, -12.75, -12.10, -11.50])

def at2017gfo_flux(dt_days, dist_mpc=40.7, zp=20.44):
    dt = np.asarray(dt_days, dtype=float)
    f = np.zeros_like(dt)
    m = (dt > 0.01) & (dt <= 14.0)
    if np.any(m):
        M_t = np.interp(dt[m], AT2017GFO_T[1:], AT2017GFO_M[1:], left=-14.0, right=-11.0)
        mu = 5.0 * np.log10(dist_mpc * 1e6 / 10.0)
        f[m] = 10.0 ** ((zp - (M_t + mu)) / 2.5)
    return f

def fetch_tesscut(ra, dec, sector, size=15, cache_dir='./tesscut_cache', retries=3):
    os.makedirs(cache_dir, exist_ok=True)
    fname = os.path.join(cache_dir, f"s{int(sector):04d}_{ra:.5f}_{dec:.5f}_{size}x{size}.fits")
    if os.path.exists(fname) and os.path.getsize(fname) > 10000:
        return fname
    url = f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.6f}&dec={dec:.6f}&y={size}&x={size}&sector={int(sector)}"
    for attempt in range(retries):
        try:
            r = requests.get(url, timeout=45)
            if r.status_code == 200 and len(r.content) > 5000:
                zf = zipfile.ZipFile(io.BytesIO(r.content))
                with open(fname, 'wb') as f:
                    f.write(zf.read(zf.namelist()[0]))
                return fname
            elif r.status_code in (400, 404, 422):
                return None
        except Exception:
            if attempt == retries - 1:
                return None
        time.sleep(1.0 * (attempt + 1))
    return None

def split_orbits(t, gap_days=0.15):
    if len(t) == 0:
        return []
    gaps = np.where(np.diff(t) > gap_days)[0]
    splits = np.split(np.arange(len(t)), gaps + 1)
    return [s for s in splits if len(s) >= 20 and (t[s[-1]] - t[s[0]]) >= 2.0]

def reduce_orbit(t, cube, bg_mask, dist_c, xx, yy, cy, cx):
    ny, nx = cube.shape[1], cube.shape[2]
    sky_med = np.nanmedian(cube[:, bg_mask], axis=1)
    sky_p20 = np.nanpercentile(sky_med, 20)
    sky_mad = 1.4826 * np.nanmedian(np.abs(sky_med - np.nanmedian(sky_med)))
    # Mask extreme Earth-shine / scattered-light spikes & momentum-dump jumps
    sky_ok = sky_med < sky_p20 + max(6.0 * sky_mad, 120.0)
    dsky = np.abs(np.diff(sky_med, prepend=sky_med[0]))
    sky_ok &= (dsky < max(6.0 * 1.4826 * np.median(dsky), 15.0))
    if sky_ok.sum() < 25:
        sky_ok = sky_med <= np.nanpercentile(sky_med, 65)
    t_o = t[sky_ok]
    c_o = cube[sky_ok].copy()
    if len(t_o) < 20:
        return None

    # 1. Per-cadence 2D quadratic background surface fitted to quiet outer pixels
    dx_bg = (xx[bg_mask] - cx) / 7.0
    dy_bg = (yy[bg_mask] - cy) / 7.0
    A_bg = np.column_stack([np.ones(bg_mask.sum()), dx_bg, dy_bg, dx_bg**2, dx_bg*dy_bg, dy_bg**2])
    coeffs, _, _, _ = np.linalg.lstsq(A_bg, c_o[:, bg_mask].T, rcond=None)
    dx_all = (xx - cx) / 7.0
    dy_all = (yy - cy) / 7.0
    surf = (coeffs[0][:, None, None]
            + coeffs[1][:, None, None] * dx_all[None]
            + coeffs[2][:, None, None] * dy_all[None]
            + coeffs[3][:, None, None] * (dx_all**2)[None]
            + coeffs[4][:, None, None] * (dx_all*dy_all)[None]
            + coeffs[5][:, None, None] * (dy_all**2)[None])
    c_o -= surf

    # 2. Per-column TESS detector strap removal (outer rows only!)
    outer_rows = np.abs(yy - cy) >= 4
    med_o = np.nanmedian(c_o, axis=0)
    for ci in range(nx):
        co = outer_rows[:, ci]
        cq = co & (med_o[:, ci] <= np.nanpercentile(med_o[co, ci], 60))
        if cq.sum() >= 3:
            c_o[:, :, ci] -= np.nanmedian(c_o[:, cq, ci], axis=1)[:, None]

    # 3. Reference subtraction + outer-field pointing-jitter & scale regression
    ref = np.nanmedian(c_o, axis=0)
    diff = c_o - ref[None]
    gy, gx = np.gradient(ref)
    fit_mask = (dist_c >= 3.0) & (np.abs(ref) < np.nanpercentile(np.abs(ref), 97))
    J = np.column_stack([gx[fit_mask], gy[fit_mask], ref[fit_mask]])
    JtJ = J.T @ J + 1e-1 * np.eye(3)
    jc = np.linalg.solve(JtJ, J.T @ diff[:, fit_mask].T)
    diff -= (jc[0][:, None, None]*gx[None] + jc[1][:, None, None]*gy[None] + jc[2][:, None, None]*ref[None])
    diff -= np.nanmedian(diff[:, bg_mask], axis=1)[:, None, None]
    diff -= np.nanmedian(diff, axis=0, keepdims=True)
    return {'t': t_o, 'diff': diff, 'ref': ref, 'sky_med': sky_med[sky_ok]}

def _prebin_orbit(t, cube, dt_target=0.020833):
    """Bin high-cadence (200s / 600s) orbit cubes to ~30-min cadences before DIA."""
    if len(t) < 60:
        return t, cube
    med_dt = float(np.median(np.diff(t)))
    if med_dt >= 0.015:
        return t, cube
    n_per = max(int(round(dt_target / med_dt)), 2)
    n_bins = len(t) // n_per
    if n_bins < 30:
        return t, cube
    use = n_bins * n_per
    tb = np.nanmedian(t[:use].reshape(n_bins, n_per), axis=1)
    cb = np.nanmedian(cube[:use].reshape(n_bins, n_per, cube.shape[1], cube.shape[2]), axis=1)
    return tb, cb

def load_and_reduce(fits_path, inject=None, prebin_30m=True, gap_days=0.15):
    """Load TESSCut FITS, validate live pixels, and reduce orbit-by-orbit."""
    if fits_path is None or not os.path.exists(fits_path):
        return None
    with fits.open(fits_path) as hdul:
        tab = hdul[1].data
        wcs_hdr = hdul[2].header
        t_all = np.asarray(tab['TIME'], dtype=float)
        flux_all = np.asarray(tab['FLUX'], dtype=float)
        qual_all = np.asarray(tab['QUALITY'], dtype=int)

    good = (qual_all == 0) & np.isfinite(t_all) & np.all(np.isfinite(flux_all), axis=(1, 2))
    t = t_all[good]
    cube = flux_all[good].copy()
    if len(t) < 50:
        return None

    # LIVE-PIXEL GUARD: reject off-chip / zero-padded cutouts!
    med_all = np.nanmedian(cube)
    frac_zero = np.mean(np.abs(cube) < 1e-4)
    if med_all < 5.0 or frac_zero > 0.15:
        return None

    ny, nx = cube.shape[1], cube.shape[2]
    cy, cx = ny // 2, nx // 2
    yy, xx = np.mgrid[0:ny, 0:nx]
    dist_c = np.hypot(yy - cy, xx - cx)

    if inject is not None:
        dt = t - inject['t0_btjd']
        f_inj = at2017gfo_flux(dt, dist_mpc=inject['dist_mpc'], zp=inject.get('zp', 20.44)) * inject.get('scale', 1.0)
        iy = cy + inject.get('dy', 0.0)
        ix = cx + inject.get('dx', 0.0)
        psf = np.exp(-0.5 * (((yy - iy)**2 + (xx - ix)**2) / 0.72**2))
        psf /= psf.sum()
        cube += f_inj[:, None, None] * psf[None, :, :]

    med_img0 = np.nanmedian(cube, axis=0)
    outer = dist_c >= 3.5
    bg_mask = outer & (med_img0 <= np.nanpercentile(med_img0[outer], 45))
    if bg_mask.sum() < 20:
        bg_mask = outer

    orbits_out = []
    for oidx in split_orbits(t, gap_days=gap_days):
        to, co = t[oidx], cube[oidx]
        if prebin_30m:
            to, co = _prebin_orbit(to, co)
        ro = reduce_orbit(to, co, bg_mask, dist_c, xx, yy, cy, cx)
        if ro is not None:
            orbits_out.append(ro)
    if not orbits_out:
        return None
    return {'orbits': orbits_out, 'bg_mask': bg_mask, 'wcs_hdr': wcs_hdr, 'ny': ny, 'nx': nx, 'cy': cy, 'cx': cx}

def bin_lc(t, f, dt_bin=0.25):
    edges = np.arange(t[0], t[-1], dt_bin)
    bt, bf = [], []
    for t0 in edges:
        m = (t >= t0) & (t < t0 + dt_bin)
        if m.sum() >= 3:
            bt.append(np.nanmedian(t[m]))
            bf.append(np.nanmedian(f[m]))
    return np.array(bt), np.array(bf)

def search_orbit_kn(orb, cy=7, cx=7, known_t0=None, dt_bin=0.25):
    """
    Search one reduced orbit for an AT 2017gfo-like kilonova at (cy, cx)
    using joint linear-baseline + template matched filter, PLUS:
      - 8 outer displaced-sky control tiles at identical t0 (spatial contrast ratio)
      - Flux-inverted negative matched filter (asymmetry null control)
      - 2D stacked difference image peak SNR (during [0.1, 2.5d] minus pre [-3.5, -0.1d])
    If known_t0 is supplied (e.g. GRB/GW trigger time in BTJD), evaluates specifically at known_t0!
    """
    t = orb['t']
    diff = orb['diff']
    lc_c = np.nansum(diff[:, cy-1:cy+2, cx-1:cx+2], axis=(1, 2))
    bt, bf = bin_lc(t, lc_c, dt_bin=dt_bin)
    if len(bt) < 14:
        return None

    # 8 surrounding control 3x3 tiles (radius 4 px from center, always inside 15x15)
    ctrl_coords = [(-4,-4),(-4,0),(-4,4),(0,-4),(0,4),(4,-4),(4,0),(4,4)]
    ctrl_lcs = []
    for dy_c, dx_c in ctrl_coords:
        yy0, xx0 = 7 + dy_c, 7 + dx_c
        _, cbf = bin_lc(t, np.nansum(diff[:, yy0-1:yy0+2, xx0-1:xx0+2], axis=(1, 2)), dt_bin=dt_bin)
        if len(cbf) == len(bt):
            ctrl_lcs.append(cbf)
    ctrl_lcs = np.array(ctrl_lcs)

    sigma_diff = 1.4826 * np.median(np.abs(np.diff(bf))) / np.sqrt(2.0)
    ctrl_sigmas = [1.4826 * np.median(np.abs(np.diff(c))) / np.sqrt(2.0) for c in ctrl_lcs]
    sigma_eff = max(sigma_diff, 0.7 * np.median(ctrl_sigmas), 0.25)

    if known_t0 is not None:
        t0_grid = np.array([known_t0])
    else:
        t0_grid = np.arange(bt[0] + 1.25, bt[-1] - 1.5, 0.25)

    best_pos = None
    best_neg_snr = -999.0

    for t0 in t0_grid:
        pre = (bt >= t0 - 4.0) & (bt < t0 - 0.1)
        post = (bt >= t0 + 0.05) & (bt <= t0 + 7.0)
        if known_t0 is None and (pre.sum() < 4 or post.sum() < 5):
            continue
        if known_t0 is not None and (pre.sum() < 2 or post.sum() < 2):
            continue
        win = (bt >= t0 - 4.0) & (bt <= t0 + 7.0)
        tw = bt[win]
        yw = bf[win]
        tpl = at2017gfo_flux(tw - t0, dist_mpc=40.7)
        if tpl.max() <= 0:
            continue
        tpl /= tpl.max()

        # Fit constant + linear trend + template (if known_t0 with short pre/post, use constant+tpl)
        if pre.sum() >= 4 and post.sum() >= 6:
            X = np.column_stack([np.ones(len(tw)), (tw - t0) / 5.0, tpl])
            idx_a = 2
        else:
            X = np.column_stack([np.ones(len(tw)), tpl])
            idx_a = 1
        try:
            XtX_inv = np.linalg.inv(X.T @ X)
        except np.linalg.LinAlgError:
            continue
        beta = XtX_inv @ (X.T @ yw)
        A = float(beta[idx_a])
        resid = yw - X @ beta
        loc_rms = 1.4826 * np.median(np.abs(resid - np.median(resid)))
        se = max(sigma_eff, loc_rms) * np.sqrt(XtX_inv[idx_a, idx_a])
        snr = A / se

        if -snr > best_neg_snr:
            best_neg_snr = float(-snr)

        if best_pos is None or snr > best_pos['snr']:
            # Compute spatial contrast vs 8 control tiles at SAME t0
            ctrl_As = np.array([(XtX_inv @ (X.T @ c[win]))[idx_a] for c in ctrl_lcs])
            ctrl_rms = float(np.sqrt(np.mean(ctrl_As**2)))
            spat_ratio = A / max(ctrl_rms, se)

            # 2D difference-image stack: median(during [0.1, 2.5d]) - median(pre [-3.5, -0.1d])
            m_pre = (t >= t0 - 3.5) & (t < t0 - 0.1)
            m_dur = (t >= t0 + 0.1) & (t <= t0 + 2.5)
            img_snr = np.nan
            if m_pre.sum() >= 3 and m_dur.sum() >= 3:
                dimg = np.nanmedian(diff[m_dur], axis=0) - np.nanmedian(diff[m_pre], axis=0)
                # Peak in central 3x3 vs MAD of outer pixels (dist >= 3)
                yy, xx = np.mgrid[0:dimg.shape[0], 0:dimg.shape[1]]
                out_m = np.hypot(yy - cy, xx - cx) >= 3.0
                out_vals = dimg[out_m]
                out_sig = 1.4826 * np.nanmedian(np.abs(out_vals - np.nanmedian(out_vals)))
                pk_val = np.nanmax(dimg[cy-1:cy+2, cx-1:cx+2]) - np.nanmedian(out_vals)
                img_snr = float(pk_val / max(out_sig, 0.05))

            best_pos = {
                'snr': float(snr), 't0': float(t0), 'amp': A, 'se': float(se),
                'T_peak': float(20.44 - 2.5*np.log10(max(A, 1e-3))),
                'sigma_6h': float(sigma_eff), 'spat_ratio': float(spat_ratio),
                'img_snr': img_snr, 'ctrl_max_A': float(np.max(np.abs(ctrl_As)))
            }

    if best_pos is None:
        return None
    best_pos['neg_snr'] = best_neg_snr
    best_pos['asym_ratio'] = best_pos['snr'] / max(best_neg_snr, 1.5)
    return best_pos

if __name__ == '__main__':
    print("=== CALIBRATION BENCHMARK (LIVE CUBES ONLY) ===")
    # 1. Known TESS transients: SN 2018fhw (S1), SN 2018exc (S1), GRB 191016A (S17)
    for name, ra, dec, sec in [
        ("SN 2018fhw (Ia, T~16.0)", 64.525833, -63.615669, 1),
        ("SN 2018exc (Ia, T~17.3)", 334.2367, -51.5197, 1),
        ("GRB 191016A (LGRB, T~15.1)", 30.2695, 24.5099, 17),
    ]:
        fp = fetch_tesscut(ra, dec, sec, 15)
        red = load_and_reduce(fp)
        if red is None:
            print(f"{name}: OFF-CHIP / REJECTED")
            continue
        res_list = [search_orbit_kn(o) for o in red['orbits']]
        res_list = [r for r in res_list if r is not None]
        best = max(res_list, key=lambda x: x['snr'])
        print(f"{name:28s}: SNR={best['snr']:6.2f} (neg={best['neg_snr']:5.2f}, asym={best['asym_ratio']:4.2f}), spat={best['spat_ratio']:5.2f}, img2D_SNR={best['img_snr']:5.2f}, T_pk={best['T_peak']:.2f}, t0={best['t0']:.2f}")

    # 2. End-to-end injection-recovery on 2 real quiet galaxies (NGC 2442 S1 & NGC 6643 S14)
    for gname, ra, dec, sec in [
        ("NGC 2442 (S1, 20 Mpc)", 114.0993, -69.5308, 1),
        ("NGC 6643 (S14, 21 Mpc)", 274.9642, 74.5684, 14),
    ]:
        fp = fetch_tesscut(ra, dec, sec, 15)
        r0 = load_and_reduce(fp)
        if r0 is None:
            print(f"{gname}: failed load")
            continue
        b0 = max([search_orbit_kn(o) for o in r0['orbits']], key=lambda x: x['snr'])
        print(f"\n{gname} UNINJECTED: 6h_sig={b0['sigma_6h']:.2f} | SNR={b0['snr']:5.2f} (neg={b0['neg_snr']:5.2f}, asym={b0['asym_ratio']:4.2f}) | spat={b0['spat_ratio']:4.2f} | img2D={b0['img_snr']:4.2f}")
        t_inj = r0['orbits'][0]['t'][0] + 4.0
        for d in [40, 60, 80, 100]:
            ri = load_and_reduce(fp, inject={'t0_btjd': t_inj, 'dist_mpc': d, 'dy': 0.2, 'dx': -0.2})
            bi = search_orbit_kn(ri['orbits'][0])
            print(f"  INJ AT2017gfo @ {d:3d} Mpc: SNR={bi['snr']:6.2f} (neg={bi['neg_snr']:4.2f}, asym={bi['asym_ratio']:5.2f}) | spat={bi['spat_ratio']:5.2f} | img2D={bi['img_snr']:5.2f} | dt={bi['t0']-t_inj:+.2f}d | T_pk={bi['T_peak']:.2f}")
