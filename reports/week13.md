# Loom-Health Weekly Drift Report

**Rows:** 644 unique (0 duplicate `reading_id`s removed)

## Plain-English Summary
- **Hall A (ALERT, n=196):** alerts=5 [rms_g (12.43), peak_g (10.20), band_low_g2 (10.26)], unseen_fw=['2.3'], unseen_models=none, missing=1.0%
- **Hall B (ALERT, n=196):** alerts=5 [rms_g (12.43), peak_g (10.41), band_low_g2 (10.41)], unseen_fw=['2.3'], unseen_models=none, missing=0.5%
- **Hall C (ALERT, n=252):** alerts=6 [rms_g (0.60), peak_g (0.45), running_speed_hz (0.54)], unseen_fw=none, unseen_models=['RL-9'], missing=2.4%

## Per-Hall Feature PSI
| Hall | Feature | PSI | Level | n |
| --- | --- | ---: | --- | ---: |
| A | rms_g | 12.4339 | ALERT | 196 |
| A | peak_g | 10.2004 | ALERT | 196 |
| A | crest_factor | 0.0242 | ok | 196 |
| A | kurtosis | 0.0609 | ok | 196 |
| A | running_speed_hz | 0.1595 | WARN | 196 |
| A | speed_jitter_pct | 0.2495 | WARN | 196 |
| A | spectral_centroid_hz | 0.0322 | ok | 196 |
| A | band_low_g2 | 10.2586 | ALERT | 196 |
| A | band_mid_g2 | 10.3542 | ALERT | 196 |
| A | band_high_g2 | 8.9270 | ALERT | 196 |
| B | rms_g | 12.4339 | ALERT | 196 |
| B | peak_g | 10.4139 | ALERT | 196 |
| B | crest_factor | 0.0507 | ok | 196 |
| B | kurtosis | 0.0508 | ok | 196 |
| B | running_speed_hz | 0.0952 | ok | 196 |
| B | speed_jitter_pct | 0.1084 | WARN | 196 |
| B | spectral_centroid_hz | 0.0599 | ok | 196 |
| B | band_low_g2 | 10.4123 | ALERT | 196 |
| B | band_mid_g2 | 11.3918 | ALERT | 196 |
| B | band_high_g2 | 10.3420 | ALERT | 196 |
| C | rms_g | 0.6028 | ALERT | 252 |
| C | peak_g | 0.4484 | ALERT | 252 |
| C | crest_factor | 0.0521 | ok | 252 |
| C | kurtosis | 0.0663 | ok | 252 |
| C | running_speed_hz | 0.5366 | ALERT | 252 |
| C | speed_jitter_pct | 0.0324 | ok | 252 |
| C | spectral_centroid_hz | 0.0474 | ok | 252 |
| C | band_low_g2 | 0.5868 | ALERT | 252 |
| C | band_mid_g2 | 0.4796 | ALERT | 252 |
| C | band_high_g2 | 0.3266 | ALERT | 252 |
