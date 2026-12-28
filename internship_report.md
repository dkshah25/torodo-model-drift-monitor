# Internship Report — Applied AI & Machine Learning

## 1. Cover Page
- **Name:** Dharmit Kunal Shah
- **PRN / Roll Number:** 25070122073
- **University:** Symbiosis International (Deemed University)
- **Institute:** Symbiosis Institute of Technology, Pune
- **Programme & Branch:** Bachelor of Technology (B.Tech.) — Computer Science and Engineering (Batch 2025–2029)
- **Organisation:** Torodo by Workora
- **Internship Field:** AI & Machine Learning
- **Internship ID:** TOR-2612-97W5GY
- **Official Period:** 26 December 2026 to 23 February 2027 (Ongoing)

---

## 2. Introduction
This report documents my ongoing applied AI and Machine Learning internship at **Torodo by Workora** (26 December 2026 to 23 February 2027; Internship ID: `TOR-2612-97W5GY`). The internship was structured around realistic, end-to-end engineering briefs in which each task began with a raw data package, starter code, and domain documentation, and was evaluated through reproducible deliverables, public GitHub repositories, and independent rubric checks. All company names (such as **Tantuvi Textiles**, a fictional power-loom weaving mill in Ichalkaranji, Maharashtra) and datasets used in these projects are synthetic and created specifically for training. Across the internship, the core emphasis was not on chasing high benchmark scores with complex models, but on diagnosing data quality, isolating pipeline faults from genuine operational changes, enforcing leakage-free evaluation protocols, and building maintainable monitoring software.

---

## 3. Project 1 — Task 2: Loom Fault Classifier from Vibration Data
**What was asked and why it mattered:**  
Tantuvi Textiles needed an automated classifier to detect four loom conditions (`normal`, `bearing_wear`, `belt_slip`, `misalignment`) from 2-second mono WAV vibration recordings (2000 Hz or 4000 Hz) so technicians could prioritize maintenance before minor faults caused loom downtime.

**What I did, step by step:**  
I audited the raw audio recordings, applied six data-cleaning rules to retain **201** labelled recordings across **24** looms (plus **6** unlabelled recordings for prediction), and extracted time- and frequency-domain features including `running_speed_hz` (0.231 importance), `band_500_1000_share` (0.164), and `spectral_centroid_hz` (0.148). Physically, belt slip lowers running speed below 10 Hz, misalignment shifts the dominant peak to ~20 Hz (twice running speed), and bearing wear elevates high-frequency energy (500–1000 Hz). I evaluated a Random Forest classifier using both `StratifiedKFold` and loom-grouped `GroupKFold` cross-validation to test generalization to unseen looms.

**Result, what went wrong, and what I learned:**  
`StratifiedKFold` achieved **0.9851** accuracy (**0.9804** pooled OOF macro-F1), whereas `GroupKFold` achieved **0.9403** accuracy (**0.9266** pooled OOF macro-F1), compared with **0.6169** accuracy (**0.1908** macro-F1) for the majority baseline. The gap between `StratifiedKFold` and `GroupKFold` showed that loom-level grouping is essential to avoid optimistic leakage when predicting on new looms.  
**Link:** https://github.com/dkshah25/Loom-Fault-Classifier-from-Vibration-Data

---

## 4. Project 2 — Task 3: Label Quality Audit and Clean-Up
**What was asked and why it mattered:**  
Tantuvi Textiles inspects finished cloth on a lit frame and captures 48×48 greyscale patches around potential defects (`ok`, `hole`, `stain`, `broken_end`, `slub`). A first classifier trained on inspector labels underperformed, and the quality head needed to know whether the labels themselves were the bottleneck before investing in a larger model.

**What I did, step by step:**  
I audited 450 training patches (1,050 annotation records from three inspectors—A, B, and C—across 9 batches of 50 images) alongside an isolated 120-image gold test set. First, I reconstructed the per-image annotation matrix and computed overall agreement (308/450 unanimous, **68.44%**; 142/450 disagreements, **31.56%**) and pairwise Cohen's $\kappa$ (`A vs B` = **0.7980**, `A vs C` = **0.5384**, `B vs C` = **0.7437**). Second, I investigated entry methods and discovered that Batches 7 and 8 collapsed to 24.00% and 12.24% `A vs C` agreement. By testing within-batch row shifts and visually inspecting contact sheets, I proved that Inspector C (`tablet` entry) was aligned with the images while Inspector A (`paper sheet, typed later`) was displaced by +1 row; realigning A by −1 row restored `A vs C` agreement to **91.84%** (Batch 7) and **87.76%** (Batch 8). Third, SHA-256 pixel hashing revealed **6** exact train–gold pixel duplicates and **3** unusable near-black frames (`patch_0016`, `patch_0102`, `patch_0158`), which were excluded. Fourth, I trained a 5-fold stratified `RBF_SVM_PatchFeatures` baseline (OOF macro-F1 = **0.7488**, accuracy = **0.7619**) to rank uncertain images and conducted a model-assisted review of the 60 lowest-confidence patches.

**Result, what went wrong, and what I learned:**  
The final cleaned dataset retained **433** images (`KEEP`: 386, `RELABEL`: 47, `REMOVE`: 9, `UNCERTAIN`: 8). Evaluated once on the untouched 120-image gold set, `C_FINAL_CLEANED` achieved **0.9153** macro-F1 (**0.9167** accuracy), outperforming `A_HOUSE_RULE` (**0.8814** macro-F1, +0.0339, 95% bootstrap CI `[+0.0081, +0.0710]`) and slightly exceeding `B_UNANIMOUS_ONLY` (**0.9077** macro-F1, +0.0076, 95% CI `[0.0000, +0.0267]`). The main limitation is that 8 uncertain images and the 20-image blind guide validation remain pending independent human review.  
**Link:** https://github.com/dkshah25/labellens

---

## 5. Project 3 — Task 4: Model Drift Diagnosis and Monitoring
**What was asked and why it mattered:**  
On 7 September 2026, Tantuvi Textiles deployed an initial loom-health model (multinomial logistic regression on 10 vibration features predicting `normal`, `bearing_wear`, `belt_slip`, or `misalignment`). After four stable weeks, Hall B technicians reported excessive false alarms, Hall C's six new looms were flagged almost every shift, and Hall A experienced increased belt-slip alerts. I was asked to diagnose what went wrong, separate pipeline bugs from genuine shop-floor changes, retrain a clean model, and ship a tested weekly drift monitor.

**What I did, step by step:**  
I began by deduplicating `production_log.csv` from 6,975 raw rows to **6,864** unique readings (**111** duplicate `reading_id`s removed), converting all timestamps to IST (Week 1 starting Monday 7 September 2026), and joining `verified_labels.csv` (**1,087** matched, **8** unmatched IDs) and `loom_register.csv`. Re-scoring the production log reproduced **6,864 / 6,864 (100%)** of the deployed model's logged predictions, but evaluation on audited readings ($n = 1,076$ scorable) showed overall accuracy of **0.8262** and macro-F1 of **0.7079**—far below the handover note's "98% accuracy" claim. Splitting by hall revealed Hall B at **0.6134** accuracy (**0.6024** macro-F1), Hall C at **0.8775** accuracy (**0.7228** macro-F1), and Hall A at **0.9711** accuracy (**0.9184** macro-F1).

Next, I fixed three bugs in the contractor's Population Stability Index (`psi()`) function (reference-based quantile binning, zero-count smoothing, and NaN handling) and computed weekly per-hall PSI. Cross-referencing feature shifts against `plant_change_log.md` and `logger_firmware_2.3_release_notes.txt` isolated three distinct root causes:
1. **Firmware 2.3 scaling bug (data pipeline problem):** Updating loggers to firmware 2.3 changed the sensor range from ±8 g to ±4 g without updating the gateway conversion factor, doubling `rms_g` and `peak_g` and quadrupling band energies (`band_*_g2`) while leaving `kurtosis` and `spectral_centroid_hz` unchanged. This hit Hall B in Week 5 (05 Oct 2026) and Hall A in Week 13 (30 Nov 2026).
2. **New RL-9 looms (unseen machine type):** Hall C commissioned six `RL-9` looms (`C-13` to `C-18`) in Week 8 (26 Oct 2026) that were absent from the initial `RL-6` training set.
3. **New drive-belt supplier lot (genuine shop-floor change):** Hall A's belt-slip increase after Week 9 (02 Nov 2026) was real, and the deployed model detected it accurately (**97.11%**).

**Result, what went wrong, and what I learned:**  
I implemented the firmware 2.3 scaling fix (`rms_g`/`peak_g` $\div 2$, `band_*_g2` $\div 4$) and trained a **retrained model** strictly on data through Week 9 (no leakage from Weeks 10–12). Evaluated on the exact same **311** audited readings from Weeks 10–12:
- **Initial model (raw):** Accuracy = **0.7010**, Macro-F1 = **0.6682** (Hall B = 0.4601, RL-9 = 0.1509)
- **Initial model (pipeline-fixed):** Accuracy = **0.8939**, Macro-F1 = **0.7623** (Hall B = 0.6218, RL-9 = 0.1509)
- **Retrained model (through Week 9):** Accuracy = **0.9486**, Macro-F1 = **0.9024** (Hall B = 0.6984, RL-9 = 0.2319)

I also completed `src/monitor.py`, ran it on `incoming_week13.csv` (`reports/week13.md`), wrote 5 passing `pytest` tests (`tests/test_monitor.py`), and verified a green GitHub Actions CI run.  
**Link:** https://github.com/dkshah25/torodo-model-drift-monitor

---

## 6. What I Learned
This internship taught me four practical engineering habits that textbooks rarely emphasize:
1. **Invariant-feature diagnostics:** Comparing which features moved (`rms_g`, `peak_g`) against which stayed invariant (`kurtosis`, `crest_factor`) immediately separated a sensor-scaling bug from mechanical wear.
2. **Process-error forensics:** In Task 3, visual inspection of contact sheets prevented me from shifting the wrong inspector's labels.
3. **Strict temporal and gold-set isolation:** Keeping Weeks 10–12 and `gold_labels.csv` completely isolated until final evaluation prevented optimistic leakage.
4. **Honest uncertainty reporting:** Reporting bootstrap confidence intervals that touch zero and marking human reviews as pending is essential for scientific credibility.

---

## 7. How It Connects to My Academic Programme
My AI & Machine Learning internship at Torodo by Workora directly complements my B.Tech. Computer Science and Engineering coursework across Semesters 1–3:
- **Python Programming & Data Structures:** Used to build modular data-processing pipelines, hash-based image deduplication (Task 3), and efficient tabular/array operations (Task 4).
- **Programming Paradigm and Problem Solving & Discrete Mathematics:** Applied to decompose ambiguous failure modes, test row-shift hypotheses, and formalize deterministic cleaning rules.
- **Linear Algebra and Calculus:** Provided the numerical foundation for feature standardization, logistic regression, and SVM decision boundaries.
- **Database Management Systems:** Informed primary-key (`reading_id`) deduplication, relational joins across `production_log.csv` and `verified_labels.csv`, and audit-trail integrity.
- **Software Engineering:** Guided version control, automated `pytest` suites, documentation, and reproducible GitHub Actions CI workflows.

---

## 8. Conclusion
If I were to extend this work, I would collect more labelled `RL-9` loom samples to improve `RL9_macro_f1` beyond 0.2319, and complete the independent human validation of the 8 uncertain patches and 20-image blind guide in Task 3. Next, I want to learn automated data-validation frameworks (such as Pandera or Great Expectations) and shadow-deployment patterns for streaming sensor pipelines.

---

## 9. Attachments
- Torodo Certificate (when issued)
- Torodo College Report (when issued)
- Public Repositories: `dkshah25/Loom-Fault-Classifier-from-Vibration-Data` (Task 2), `dkshah25/labellens` (Task 3), and `dkshah25/torodo-model-drift-monitor` (Task 4)
