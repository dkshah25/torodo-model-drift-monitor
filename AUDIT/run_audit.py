"""Independent Final Audit for Task 4: Model Drift Diagnosis and Monitoring."""
from __future__ import annotations

import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
checks = []

def add(name: str, ok: bool, detail: str):
    checks.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})

p01 = json.loads((ROOT / "outputs" / "phase0_1_summary.json").read_text(encoding="utf-8"))["cleaning"]
add("Cleaning counts", p01["cleaned_production_rows"] == 6864 and p01["duplicate_reading_id_removed"] == 111, str(p01["cleaned_production_rows"]))

p23 = json.loads((ROOT / "outputs" / "phase2_3_summary.json").read_text(encoding="utf-8"))
add("V1 100% reproduction", p23["v1_reproduction_matches"] == 6864, f"{p23['v1_reproduction_matches']}/6864")

v2 = pd.read_csv(ROOT / "outputs" / "v2_comparison.csv")
add("V2 comparison (3 models)", len(v2) == 3, str(v2["macro_f1"].tolist()))

w13 = pd.read_csv(ROOT / "outputs" / "week13_monitoring_results.csv")
add("Week 13 monitor", set(w13["hall"].unique()) == {"A", "B", "C"}, f"rows={len(w13)}")

add("Factory message & memo", (ROOT / "reports" / "factory_message.md").exists() and (ROOT / "memo.md").exists(), "present")
add("Internship report & viva", (ROOT / "internship_report.md").exists() and (ROOT / "viva_answers.md").exists(), "present")

pd.DataFrame(checks).to_csv(ROOT / "AUDIT" / "PROJECT_CHECKLIST.csv", index=False)
print("TASK 4 INDEPENDENT AUDIT:", pd.Series([c["status"] for c in checks]).value_counts().to_dict())
