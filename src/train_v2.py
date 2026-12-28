"""Phase 5: Pipeline Repair (Firmware 2.3) and Model v2 Training (<= Week 9) & Evaluation (Weeks 10-12)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(r"D:\Torodo\Task 4\torodo-ai-machine-learning-task-4\torodo-ai-machine-learning-task-4")
OUT = ROOT / "outputs"
MOD = ROOT / "models"
MOD.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "model"))
from score_v1 import load_model, score_row

CLASSES = ["normal", "bearing_wear", "belt_slip", "misalignment"]
FEATURES = [
    "rms_g", "peak_g", "crest_factor", "kurtosis",
    "running_speed_hz", "speed_jitter_pct", "spectral_centroid_hz",
    "band_low_g2", "band_mid_g2", "band_high_g2",
]
LOG_FEATS = {"rms_g", "peak_g", "crest_factor", "kurtosis", "speed_jitter_pct", "band_low_g2", "band_mid_g2", "band_high_g2"}


def apply_firmware_fix(df: pd.DataFrame) -> pd.DataFrame:
    """Correct firmware 2.3 +/-4g (8192 counts/g) readings back to +/-8g (4096 counts/g)."""
    out = df.copy()
    mask = out["firmware"].astype(str) == "2.3"
    for c in ["rms_g", "peak_g"]:
        out.loc[mask, c] = out.loc[mask, c] / 2.0
    for c in ["band_low_g2", "band_mid_g2", "band_high_g2"]:
        out.loc[mask, c] = out.loc[mask, c] / 4.0
    return out


def featurize(df: pd.DataFrame) -> np.ndarray:
    X = df[FEATURES].copy()
    for c in LOG_FEATS:
        X[c] = np.log(np.maximum(X[c].astype(float), 1e-6))
    X["is_rl9"] = (df["loom_model"].astype(str) == "RL-9").astype(float)
    return X.values


ref = pd.read_csv(ROOT / "data" / "reference_window.csv", keep_default_na=False)
loom_reg = pd.read_csv(ROOT / "data" / "loom_register.csv", keep_default_na=False)
ref = ref.merge(loom_reg[["loom_id", "loom_model"]], on="loom_id", how="left")
for f in FEATURES:
    ref[f] = pd.to_numeric(ref[f], errors="coerce")

prod = pd.read_csv(OUT / "cleaned_production_data.csv", keep_default_na=False)
for f in FEATURES:
    prod[f] = pd.to_numeric(prod[f], errors="coerce")

# Training set: reference_window + audited Weeks 1-9 (with firmware fix)
aud = prod[(prod["verified_label"] != "") & (~prod["has_missing_feature"])].copy()
train_w1_9 = apply_firmware_fix(aud[aud["week"] <= 9].copy())
train_w1_9["label"] = train_w1_9["verified_label"]

train_df = pd.concat([ref[FEATURES + ["loom_model", "label"]], train_w1_9[FEATURES + ["loom_model", "label"]]], ignore_index=True)

clf_v2 = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, random_state=42))
clf_v2.fit(featurize(train_df), train_df["label"].values)
joblib.dump({"model": clf_v2, "features": FEATURES, "classes": CLASSES, "cutoff_week": 9}, MOD / "model_v2.joblib")

# Evaluation set: audited Weeks 10-12
test_raw = aud[aud["week"].between(10, 12)].copy()
test_fix = apply_firmware_fix(test_raw)

model_v1 = load_model(ROOT / "model" / "model_v1.json")
pred_v1_raw = [score_row({f: r[f] for f in FEATURES}, model_v1)[0] for _, r in test_raw.iterrows()]
pred_v1_fix = [score_row({f: r[f] for f in FEATURES}, model_v1)[0] for _, r in test_fix.iterrows()]
pred_v2 = clf_v2.predict(featurize(test_fix))

y_true = test_raw["verified_label"].values
rows = []
for name, y_pred in [("v1_raw", pred_v1_raw), ("v1_pipeline_fixed", pred_v1_fix), ("v2_retrained_w9", pred_v2)]:
    hb = test_raw["hall"] == "B"
    rl9 = test_raw["loom_model"] == "RL-9"
    rows.append({
        "model": name,
        "n_eval": len(y_true),
        "accuracy": round(float(accuracy_score(y_true, y_pred)), 4),
        "macro_f1": round(float(f1_score(y_true, y_pred, labels=CLASSES, average="macro", zero_division=0)), 4),
        "hall_B_macro_f1": round(float(f1_score(y_true[hb], np.array(y_pred)[hb], labels=CLASSES, average="macro", zero_division=0)), 4),
        "RL9_macro_f1": round(float(f1_score(y_true[rl9], np.array(y_pred)[rl9], labels=CLASSES, average="macro", zero_division=0)), 4),
    })

comp_df = pd.DataFrame(rows)
comp_df.to_csv(OUT / "v2_comparison.csv", index=False)
print("PHASE 5 V2 COMPARISON COMPLETE")
print(comp_df.to_string(index=False))
