# Task 4: Model Drift Diagnosis and Monitoring

End-to-end drift diagnosis, root-cause investigation, pipeline repair, time-based Model v2 retraining, and production monitoring for Tantuvi Textiles (synthetic Torodo exercise).

## Cleaning & Reproduction Summary
- **Raw `production_log.csv`:** 6,975 rows -> **111** duplicate `reading_id`s removed -> **6,864** unique readings (Weeks 1–12 IST, Week 1 = 7 Sep 2026).
- **Missing features / `NO_SCORE`:** 65 rows.
- **Audited labels (`verified_labels.csv`):** 1,095 total -> **1,087** matched, **8** unmatched (`PR-O00433`, `PR-O00761`, `PR-O01271`, `PR-O03295`, `PR-O04848`, `PR-O06281`, `PR-O06330`, `PR-O06726`).
- **Model v1 reproduction:** **6,864 / 6,864 (100%)** exact match; audited accuracy = **0.8262**, macro-F1 = **0.7079** (Hall A: 0.9711 acc, Hall B: 0.6134 acc, Hall C: 0.8775 acc).

## Model Comparison (Audited Weeks 10–12, $n = 311$)
| Model | Accuracy | Macro-F1 | Hall B Macro-F1 | RL-9 Macro-F1 |
| --- | ---: | ---: | ---: | ---: |
| `v1_raw` | 0.7010 | 0.6682 | 0.4601 | 0.1509 |
| `v1_pipeline_fixed` | 0.8939 | 0.7623 | 0.6218 | 0.1509 |
| `v2_retrained_w9` | **0.9486** | **0.9024** | **0.6984** | **0.2319** |

## Quick Reproduction (5 Commands)
```bash
pip install -r starter/requirements.txt pytest
python src/train_v2.py
python src/monitor.py --reference data/reference_window.csv --current data/incoming_week13.csv --out reports/week13.md --out-csv outputs/week13_monitoring_results.csv --loom-register data/loom_register.csv
pytest tests/ -q
python AUDIT/run_audit.py
```

- **Executed Notebook:** [notebooks/model_drift_diagnosis.ipynb](notebooks/model_drift_diagnosis.ipynb)
- **Reports & Deliverables:** [reports/week13.md](reports/week13.md) | [reports/root_causes.md](reports/root_causes.md) | [memo.md](memo.md)
- **Internship Deliverables:** [internship_report.md](internship_report.md) ([PDF](internship_report.pdf)) | [internship_slides.pptx](internship_slides.pptx) ([PDF](internship_slides.pdf)) | [viva_answers.md](viva_answers.md)
- *Disclaimer: All data is synthetic and created for Torodo.*
