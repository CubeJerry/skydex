"""Anonymous downloader with a byte ledger and a hard cap, for the supernova time-dilation study.

Usage: sntd_fetch.py URL OUTFILE [URL OUTFILE ...]
       sntd_fetch.py --head URL [URL ...]
       sntd_fetch.py --total
Every request is logged to results/sn_time/transfer_ledger.csv (url, bytes received, status).
"""
import csv
import os
import sys
import time
import urllib.request
import urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "results", "sn_time", "transfer_ledger.csv")
CAP = 150e6
UA = "generic-http-client/1.0"


def total():
    if not os.path.exists(LEDGER):
        return 0
    with open(LEDGER) as f:
        return sum(int(r["bytes"]) for r in csv.DictReader(f))


def log(url, n, status, note=""):
    new = not os.path.exists(LEDGER)
    with open(LEDGER, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["utc", "url", "bytes", "status", "note"])
        w.writerow([time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), url, n, status, note])


def head(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            n = r.headers.get("Content-Length")
            log(url, 400, r.status, "HEAD")
            return int(n) if n else None
    except urllib.error.HTTPError as e:
        log(url, 400, e.code, "HEAD")
        return None


def fetch(url, out, max_bytes=None, retries=3):
    """Download url to out. Refuses if the ledger total plus this file would pass the cap."""
    if os.path.exists(out) and os.path.getsize(out) > 0:
        return os.path.getsize(out)
    for k in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                n = r.headers.get("Content-Length")
                if n and total() + int(n) > CAP:
                    raise SystemExit(f"cap: {url} is {n} bytes, ledger at {total()}")
                if max_bytes and n and int(n) > max_bytes:
                    raise SystemExit(f"too large: {url} is {n} bytes > {max_bytes}")
                data = r.read()
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as f:
                f.write(data)
            log(url, len(data), 200)
            return len(data)
        except urllib.error.HTTPError as e:
            log(url, 300, e.code, "error")
            if e.code == 404:
                return None
            time.sleep(2 + 3 * k)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            log(url, 0, -1, repr(e)[:80])
            time.sleep(2 + 3 * k)
    return None


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--total":
        print(f"{total()} bytes = {total() / 1e6:.2f} MB")
    elif a and a[0] == "--head":
        for u in a[1:]:
            print(head(u), u)
    else:
        for u, o in zip(a[0::2], a[1::2]):
            print(fetch(u, o), o)
        print(f"ledger total {total() / 1e6:.2f} MB")
