# Memo to the Maintenance Head — Tantuvi Textiles

**Subject:** Loom-Health Model v1 Diagnosis, Pipeline Fix, and Model v2 Results

- **What happened:** Model v1's drop in Hall B (accuracy **61.34%**) was caused by a **firmware 2.3 scaling bug** (05 Oct 2026) that doubled `rms_g`/`peak_g` and quadrupled band energies. The same update hit **Hall A in Week 13** (30 Nov 2026). Hall C's alerts came from **6 new RL-9 looms** (26 Oct 2026) unseen during training. Hall A's belt-slip increase (02 Nov 2026) is **genuine** (v1 accuracy **97.11%**).
- **Impact of Fix & Retraining (Weeks 10–12, $n=311$):**
  - `v1_raw`: Macro-F1 = **0.6682** (Accuracy = 0.7010)
  - `v1_pipeline_fixed`: Macro-F1 = **0.7623** (Accuracy = 0.8939)
  - `v2_retrained_w9`: Macro-F1 = **0.9024** (Accuracy = **0.9486**)
- **Next steps:** Deploy the firmware 2.3 scaling fix + Model v2, run `src/monitor.py` weekly, and retrain whenever `ALERT` PSI (>0.25) persists for a new machine type.
