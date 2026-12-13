#!/usr/bin/env python3
"""Recompute the H-alpha line measurements for NGC4941-106 from its single DESI DR1 exposure.

Input: fibre2775_r5_120458.csv (same folder) = DESI DR1 tile 22152, petal 5, fibre 2775, exposure 120458,
r camera (5760-7620 A, vacuum, barycentric), calibrated flux (cframe, 1e-17 erg/s/cm2/A), inverse variance,
pipeline mask, sky model (electrons) for this fibre and the median over the petal, and the 11 diagonals of the
DESI resolution matrix at each pixel (used for the instrumental line-spread function, LSF).

Prints: the LSF width, the LSF matched-filter S/N of the 6595 A feature, the same filter at every other
sky-clean pixel of the fibre (look-elsewhere check), a fit of line centre and width, chi-square of an
LSF-shaped line against a one-pixel spike and a two-pixel boxcar, cz for H-alpha, and the S/N at the
expected [NII] and [SII] positions. Python 3 standard library only.

Usage: python3 line_snr.py [--plot]   (--plot prints the wavelength / flux / error rows shown on Skydex)
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
C_KMS = 299792.458
HALPHA_VAC = 6564.61
LAM0 = 6595.2          # wavelength where the feature was found


def load():
    rows = list(csv.DictReader(open(os.path.join(HERE, "fibre2775_r5_120458.csv"))))
    w = [float(r["wave_vac_A"]) for r in rows]
    f = [float(r["flux_1e17"]) for r in rows]
    iv = [float(r["ivar"]) for r in rows]
    m = [int(r["mask"]) for r in rows]
    skym = [float(r["sky_median_petal_e"]) for r in rows]
    res = [[float(r[f"res{k}"]) for k in range(11)] for r in rows]
    return w, f, iv, m, skym, res


def median(v):
    s = sorted(v); n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def running_median(v, size=61):
    """Running median with mirror ('reflect') edges, as scipy.ndimage.median_filter(mode='reflect')."""
    h = size // 2; n = len(v)
    ext = v[h - 1::-1] + v + v[:n - h - 1:-1]
    return [median(ext[i:i + size]) for i in range(n)]


def kernel(res, j):
    k = res[j][::-1]; s = sum(k)
    return [x / s for x in k]


def matched_filter(r, iv, res, jc):
    k = kernel(res, jc); jj = range(jc - 5, jc + 6)
    num = sum(r[j] * kk * iv[j] for j, kk in zip(jj, k))
    den = sum(kk * kk * iv[j] for j, kk in zip(jj, k))
    a = num / den
    return a, a * math.sqrt(den)


def main():
    w, f, iv, m, skym, res = load()
    n = len(w)
    cont = running_median(f, 61)
    r = [f[j] - cont[j] for j in range(n)]
    j0 = min(range(n), key=lambda j: abs(w[j] - LAM0))
    dl = w[1] - w[0]

    k = kernel(res, j0); d = range(-5, 6)
    mu = sum(x * kk for x, kk in zip(d, k))
    sig_lsf = math.sqrt(sum((x - mu) ** 2 * kk for x, kk in zip(d, k)))
    print(f"LSF at {w[j0]:.1f} A: sigma {sig_lsf:.2f} px, FWHM {2.3548*sig_lsf:.2f} px = {2.3548*sig_lsf*dl:.2f} A "
          f"({2.3548*sig_lsf*dl/w[j0]*C_KMS:.0f} km/s)")
    print(f"pipeline mask at feature pixels {j0-1}..{j0+1}: {m[j0-1:j0+2]}")

    amp, snr = matched_filter(r, iv, res, j0)
    print(f"LSF matched-filter S/N of the feature at {w[j0]:.1f} A: {snr:.2f}")

    # look-elsewhere: same filter at every other pixel away from the feature and from strong sky lines
    thr = median(skym) * 1.3
    sky_line = [s > thr for s in skym]
    js = [j for j in range(150, 2180) if abs(j - j0) > 8 and not any(sky_line[max(0, j - 3):j + 4])]
    nul = [matched_filter(r, iv, res, j)[1] for j in js]
    mn = sum(nul) / len(nul); sd = math.sqrt(sum((x - mn) ** 2 for x in nul) / len(nul))
    print(f"same filter at {len(js)} other sky-clean pixels: sd {sd:.2f}, max {max(nul):.2f}, "
          f"number >= {snr:.2f}: {sum(1 for x in nul if x >= snr)}")

    # Gaussian fit (grid in centre and width; amplitude and constant solved linearly)
    jj = list(range(j0 - 8, j0 + 9))
    y = [r[j] for j in jj]; e = [1 / math.sqrt(iv[j]) for j in jj]
    best = None
    for ic in range(-300, 301):
        c = j0 + ic * 0.01
        for isg in range(20, 300):
            sg = isg * 0.01
            g = [math.exp(-0.5 * ((j - c) / sg) ** 2) for j in jj]
            # weighted linear least squares for y = A g + B
            sw = sum(1 / ei ** 2 for ei in e); sg_ = sum(gi / ei ** 2 for gi, ei in zip(g, e))
            sgg = sum(gi * gi / ei ** 2 for gi, ei in zip(g, e))
            sy = sum(yi / ei ** 2 for yi, ei in zip(y, e)); sgy = sum(gi * yi / ei ** 2 for gi, yi, ei in zip(g, y, e))
            det = sgg * sw - sg_ * sg_
            A = (sgy * sw - sg_ * sy) / det; B = (sgg * sy - sg_ * sgy) / det
            if A <= 0:
                continue
            chi = sum(((yi - A * gi - B) / ei) ** 2 for yi, gi, ei in zip(y, g, e))
            if best is None or chi < best[0]:
                best = (chi, A, c, sg, B)
    chi, A, c, sg, B = best
    lam_c = w[0] + c * dl
    flux = A * sg * dl * math.sqrt(2 * math.pi)
    cz = (lam_c / HALPHA_VAC - 1) * C_KMS
    print(f"Gaussian fit: centre {lam_c:.2f} A, sigma {sg:.2f} px (LSF {sig_lsf:.2f} px), flux {flux:.1f}e-17 erg/s/cm2")
    print(f"cz if H-alpha (vacuum {HALPHA_VAC} A): {cz:.0f} km/s")

    # chi-square: no line / LSF-shaped line / 1-px spike / 2-px boxcar (best position within +-2 px)
    def fit(t):
        a = sum(yi * ti / ei ** 2 for yi, ti, ei in zip(y, t, e)) / sum(ti * ti / ei ** 2 for ti, ei in zip(t, e))
        return sum(((yi - a * ti) / ei) ** 2 for yi, ti, ei in zip(y, t, e))
    out = {"LSF line": 1e9, "1-px spike": 1e9, "2-px boxcar": 1e9}
    for jc in range(j0 - 2, j0 + 3):
        kk = kernel(res, jc)
        t_lsf = [kk[j - jc + 5] if abs(j - jc) <= 5 else 0.0 for j in jj]
        out["LSF line"] = min(out["LSF line"], fit(t_lsf))
        out["1-px spike"] = min(out["1-px spike"], fit([1.0 if j == jc else 0.0 for j in jj]))
        out["2-px boxcar"] = min(out["2-px boxcar"], fit([1.0 if j in (jc, jc + 1) else 0.0 for j in jj]))
    chi0 = sum((yi / ei) ** 2 for yi, ei in zip(y, e))
    print(f"chi2 over {len(jj)} px: no line {chi0:.1f}; " + "; ".join(f"{a} {b:.1f}" for a, b in out.items()))

    z = cz / C_KMS
    for name, lam in [("[NII]6585", 6585.27), ("[SII]6718", 6718.29), ("[SII]6733", 6732.67), ("HeI6680", 6679.99)]:
        jl = min(range(n), key=lambda j: abs(w[j] - lam * (1 + z)))
        print(f"{name} at {lam*(1+z):.1f} A: LSF-filter S/N {matched_filter(r, iv, res, jl)[1]:+.2f}")

    if "--plot" in sys.argv:
        for j in range(n):
            if 6560 <= w[j] <= 6640:
                print(f"[{w[j]:.1f}, {f[j]:.3f}, {1/math.sqrt(iv[j]) if iv[j] > 0 else 0:.3f}]  mask={m[j]}")


if __name__ == "__main__":
    main()
