# Loom-Health Weekly Drift Report

**Rows:** 644 unique (0 duplicate `reading_id`s removed)

## Plain-English Summary
- **Hall A (alarm, n=196):** alerts=5 [rms_g (12.43), peak_g (10.20), band_low_g2 (10.26)], unseen_fw=['2.3'], unseen_models=none, missing=1.0%
- **Hall B (alarm, n=196):** alerts=5 [rms_g (12.43), peak_g (10.41), band_low_g2 (10.41)], unseen_fw=['2.3'], unseen_models=none, missing=0.5%
- **Hall C (alarm, n=252):** alerts=6 [rms_g (0.60), peak_g (0.45), running_speed_hz (0.54)], unseen_fw=none, unseen_models=['RL-9'], missing=2.4%

## Per-Hall Feature PSI
| Hall | Feature | PSI | Level | n |
| --- | --- | ---: | --- | ---: |
| A | rms_g | 12.4339 | alarm | 196 |
| A | peak_g | 10.2004 | alarm | 196 |
| A | crest_factor | 0.0242 | OK | 196 |
| A | kurtosis | 0.0609 | OK | 196 |
| A | running_speed_hz | 0.1595 | watch | 196 |
| A | speed_jitter_pct | 0.2495 | watch | 196 |
| A | spectral_centroid_hz | 0.0322 | OK | 196 |
| A | band_low_g2 | 10.2586 | alarm | 196 |
| A | band_mid_g2 | 10.3542 | alarm | 196 |
| A | band_high_g2 | 8.9270 | alarm | 196 |
| B | rms_g | 12.4339 | alarm | 196 |
| B | peak_g | 10.4139 | alarm | 196 |
| B | crest_factor | 0.0507 | OK | 196 |
| B | kurtosis | 0.0508 | OK | 196 |
| B | running_speed_hz | 0.0952 | OK | 196 |
| B | speed_jitter_pct | 0.1084 | watch | 196 |
| B | spectral_centroid_hz | 0.0599 | OK | 196 |
| B | band_low_g2 | 10.4123 | alarm | 196 |
| B | band_mid_g2 | 11.3918 | alarm | 196 |
| B | band_high_g2 | 10.3420 | alarm | 196 |
| C | rms_g | 0.6028 | alarm | 252 |
| C | peak_g | 0.4484 | alarm | 252 |
| C | crest_factor | 0.0521 | OK | 252 |
| C | kurtosis | 0.0663 | OK | 252 |
| C | running_speed_hz | 0.5366 | alarm | 252 |
| C | speed_jitter_pct | 0.0324 | OK | 252 |
| C | spectral_centroid_hz | 0.0474 | OK | 252 |
| C | band_low_g2 | 0.5868 | alarm | 252 |
| C | band_mid_g2 | 0.4796 | alarm | 252 |
| C | band_high_g2 | 0.3266 | alarm | 252 |
