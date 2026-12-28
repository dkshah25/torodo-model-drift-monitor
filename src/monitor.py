"""Production Drift Monitor CLI for Loom-Health Readings."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from psi import psi

FEATURES = [
    "rms_g", "peak_g", "crest_factor", "kurtosis",
    "running_speed_hz", "speed_jitter_pct", "spectral_centroid_hz",
    "band_low_g2", "band_mid_g2", "band_high_g2",
]
WARN = 0.10
ALERT = 0.25


def level(val: float) -> str:
    if not np.isfinite(val):
        return "watch"
    if val > ALERT:
        return "alarm"
    if val > WARN:
        return "watch"
    return "OK"


def run_monitor(ref_path: Path, cur_path: Path, out_md: Path, out_csv: Path | None = None, loom_reg_path: Path | None = None) -> int:
    ref = pd.read_csv(ref_path, keep_default_na=False)
    cur_raw = pd.read_csv(cur_path, keep_default_na=False)

    n_raw = len(cur_raw)
    cur = cur_raw.drop_duplicates(subset=["reading_id"], keep="first").copy()
    n_dups = n_raw - len(cur)

    for f in FEATURES:
        ref[f] = pd.to_numeric(ref[f], errors="coerce")
        cur[f] = pd.to_numeric(cur[f], errors="coerce")

    if loom_reg_path and loom_reg_path.exists():
        lr = pd.read_csv(loom_reg_path, keep_default_na=False)
        ref = ref.merge(lr[["loom_id", "loom_model"]], on="loom_id", how="left")
        cur = cur.merge(lr[["loom_id", "loom_model"]], on="loom_id", how="left")

    ref_fw = set(ref["firmware"].astype(str).unique())
    ref_models = set(ref["loom_model"].astype(str).unique()) if "loom_model" in ref.columns else set()

    results = []
    hall_summaries = []
    for hall in sorted(cur["hall"].unique()):
        sub = cur[cur["hall"] == hall]
        miss_share = float(sub[FEATURES].isna().any(axis=1).mean())
        unseen_fw = sorted(set(sub["firmware"].astype(str).unique()) - ref_fw)
        unseen_mod = sorted(set(sub["loom_model"].astype(str).unique()) - ref_models) if "loom_model" in sub.columns else []

        alerts, warns = [], []
        for f in FEATURES:
            val = psi(ref[f].values, sub[f].values)
            lvl = level(val)
            results.append({"hall": hall, "feature": f, "psi": round(val, 4), "level": lvl, "n": len(sub)})
            if lvl == "alarm":
                alerts.append(f"{f} ({val:.2f})")
            elif lvl == "watch":
                warns.append(f"{f} ({val:.2f})")

        status = "alarm" if alerts else ("watch" if warns else "OK")
        hall_summaries.append(
            f"- **Hall {hall} ({status}, n={len(sub)}):** "
            f"alerts={len(alerts)} [{', '.join(alerts[:3])}], "
            f"unseen_fw={unseen_fw or 'none'}, unseen_models={unseen_mod or 'none'}, missing={miss_share:.1%}"
        )

    res_df = pd.DataFrame(results)
    if out_csv:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        res_df.to_csv(out_csv, index=False)

    out_md.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Loom-Health Weekly Drift Report\n",
        f"**Rows:** {len(cur)} unique ({n_dups} duplicate `reading_id`s removed)\n",
        "## Plain-English Summary",
        *hall_summaries,
        "\n## Per-Hall Feature PSI",
        "| Hall | Feature | PSI | Level | n |",
        "| --- | --- | ---: | --- | ---: |",
    ]
    for r in results:
        lines.append(f"| {r['hall']} | {r['feature']} | {r['psi']:.4f} | {r['level']} | {r['n']} |")
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reference", required=True)
    ap.add_argument("--current", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--out-csv", default=None)
    ap.add_argument("--loom-register", default=None)
    args = ap.parse_args()
    return run_monitor(
        Path(args.reference),
        Path(args.current),
        Path(args.out),
        Path(args.out_csv) if args.out_csv else None,
        Path(args.loom_register) if args.loom_register else None,
    )


if __name__ == "__main__":
    sys.exit(main())
