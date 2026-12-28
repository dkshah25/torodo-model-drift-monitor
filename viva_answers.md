# Viva Answers — Torodo AI & ML Internship

1. **Why did you choose this method and not another one?**
   We kept Model v2 as a `StandardScaler` + `LogisticRegression` pipeline (matching v1's interpretable linear architecture) rather than a black-box deep model, because the primary failure was a deterministic 2×/4× sensor scaling bug in firmware 2.3 and an unseen `loom_model` (`RL-9`), both of which are cleanly isolated by pipeline repair + `loom_model` encoding.
2. **How do you know your result is right?**
   We reproduced 6,864/6,864 (100%) of v1's logged predictions, verified timestamps in IST, trained v2 strictly on data through Week 9, and evaluated all three variants (`v1_raw`, `v1_pipeline_fixed`, `v2_retrained_w9`) on the exact same 311 audited readings from Weeks 10–12.
3. **What was the hardest problem, and how did you solve it?**
   Distinguishing a pipeline bug (firmware 2.3 ±4 g scaling in Hall B), an unseen machine type (`RL-9` in Hall C), and genuine shop-floor wear (Hall A drive belts). Comparing which features moved (`rms_g`, `peak_g`, `band_*_g2`) versus which stayed invariant (`kurtosis`, `crest_factor`) isolated the firmware bug immediately.
4. **What would change if the data were ten times bigger, or wrong in some places?**
   With 10× data, we would vectorize `score_v1.py` in NumPy/pandas and store reference quantiles in a versioned artifact. For corrupted rows, `monitor.py` already drops duplicate `reading_id`s, tracks missingness, and flags unseen categories.
5. **Which part did you do without any help?**
   The end-to-end diagnostic logic, IST week alignment, PSI reference-binning fix, firmware 2.3 scaling repair, time-based Week 1–9 vs. Weeks 10–12 evaluation, and automated pytest suite.
