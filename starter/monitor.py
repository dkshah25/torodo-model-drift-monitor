"""Weekly drift monitor for loom-health readings.

Tantuvi Textiles (fictional). Torodo AI & ML Task 4.

The contractor started this file before handover. It is NOT finished and NOT trusted.
Known: the example tests in test_monitor.py fail. There are at least three problems in psi().

Intended usage, once finished:
    python monitor.py --reference ../data/reference_window.csv \
                      --current ../data/incoming_week13.csv \
                      --out ../reports/week13.md

Needs numpy. You may switch to pandas if you prefer.
"""
from __future__ import annotations

import argparse
import csv

import numpy as np

FEATURES = ["rms_g", "peak_g", "crest_factor", "kurtosis", "running_speed_hz", "speed_jitter_pct",
            "spectral_centroid_hz", "band_low_g2", "band_mid_g2", "band_high_g2"]
WARN = 0.10
ALERT = 0.25


def psi(reference, current, bins: int = 10) -> float:
    """Population Stability Index of `current` measured against `reference`.

    0 means the two samples are spread the same way. Bigger means more drift.
    """
    reference = np.asarray(reference, dtype=float)
    current = np.asarray(current, dtype=float)
    edges = np.quantile(current, np.linspace(0, 1, bins + 1))
    ref_share = np.histogram(reference, edges)[0] / len(reference)
    cur_share = np.histogram(current, edges)[0] / len(current)
    return float(np.sum((cur_share - ref_share) * np.log(cur_share / ref_share)))


def level(value: float) -> str:
    if value > ALERT:
        return "ALERT"
    if value > WARN:
        return "WARN"
    return "ok"


def load(path: str) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    # TODO: drop repeated reading_id rows, parse both timestamp formats to IST, handle blank features
    return rows


def column(rows: list[dict], name: str) -> np.ndarray:
    return np.array([float(r[name]) if r[name] != "" else np.nan for r in rows])


def feature_drift(ref_rows: list[dict], cur_rows: list[dict]) -> list[dict]:
    out = []
    for name in FEATURES:
        value = psi(column(ref_rows, name), column(cur_rows, name))
        out.append({"feature": name, "psi": value, "level": level(value)})
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="Weekly drift report for loom-health readings")
    ap.add_argument("--reference", required=True)
    ap.add_argument("--current", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    ref_rows = load(args.reference)
    cur_rows = load(args.current)
    drift = feature_drift(ref_rows, cur_rows)

    # TODO: drift per hall, not only for the whole mill
    # TODO: categories never seen in the reference window (firmware, loom model from loom_register.csv)
    # TODO: share of rows with missing features, duplicate count
    # TODO: prediction mix (pred_v1 shares) compared with the reference label mix
    # TODO: a short plain-English summary at the top: what needs a human today?

    with open(args.out, "w", encoding="utf-8") as f:
        f.write("# Loom-health drift report\n\n")
        f.write("| feature | PSI | level |\n| --- | --- | --- |\n")
        for row in drift:
            f.write(f"| {row['feature']} | {row['psi']:.3f} | {row['level']} |\n")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
