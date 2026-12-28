# Internship Report — AI & Machine Learning (Torodo by Workora)

## 1. Introduction
This report summarizes my applied Machine Learning internship projects completed through Torodo by Workora (online, self-paced with independent rubric review). All company names (Tantuvi Textiles) and datasets are synthetic and created for training.

## 2. Project 1: Label Quality Audit and Clean-Up (Task 3)
- **Objective:** Audit 450 synthetic fabric-patch images (1,050 inspector annotations, 120 isolated gold images) to diagnose why a baseline classifier underperformed.
- **What I did:** Reconstructed the annotation matrix, computed pairwise Cohen's $\kappa$ (`A vs B` = 0.7980, `A vs C` = 0.5384), identified a 1-row paper-sheet transcription shift in Inspector A's Batches 7–8, excluded 6 train–gold pixel duplicates and 3 near-black frames, and ran 5-fold stratified OOF review (`RBF_SVM_PatchFeatures`).
- **Result:** On the isolated 120-image gold set, cleaning raised macro-F1 from **0.8814** (house-rule, $n=441$) to **0.9153** (cleaned, $n=433$; +0.0339, 95% CI `[+0.0081, +0.0710]`).

## 3. Project 2: Model Drift Diagnosis and Monitoring (Task 4)
- **Objective:** Diagnose why loom-health model v1 deteriorated after deployment, repair the pipeline, retrain v2 without leakage, and build a production drift monitor.
- **What I did:** Deduplicated 6,975 raw rows to 6,864 unique IST-aligned readings, reproduced 100% of v1 predictions (audited accuracy **0.8262**, macro-F1 **0.7079**), fixed `psi()` in `src/psi.py`, and isolated three root causes: (1) firmware 2.3 ±4 g scaling bug in Hall B (Week 5) and Hall A (Week 13), (2) 6 new `RL-9` looms in Hall C (Week 8), and (3) genuine belt-slip increase in Hall A (Week 9).
- **Result:** On audited Weeks 10–12 ($n=311$), `v1_raw` achieved **0.6682** macro-F1, `v1_pipeline_fixed` reached **0.7623**, and `v2_retrained_w9` reached **0.9024** (**0.9486** accuracy).

## 4. What I Learned & Conclusion
I learned to separate data-pipeline bugs from genuine concept/shop-floor drift using invariant features, enforce strict time-based evaluation splits, and ship tested CLI monitors (`pytest` + GitHub Actions).
