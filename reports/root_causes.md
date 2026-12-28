# Root-Cause Analysis

| Root Cause | First Date (IST) | Scope | Affected Features | Unaffected Features | Type | Corrective Action |
| --- | --- | --- | --- | --- | --- | --- |
| Firmware 2.3 ±4g scaling bug | 05 Oct 2026 (W5) Hall B; 30 Nov 2026 (W13) Hall A | Hall B (W5–12), Hall A (W13) | `rms_g`, `peak_g` (2×), `band_*_g2` (4×) | `kurtosis`, `crest_factor`, `running_speed_hz`, `spectral_centroid_hz` | Data pipeline problem | Divide `rms_g`/`peak_g` by 2 and `band_*_g2` by 4 when `firmware == "2.3"` |
| Six new RL-9 looms (`C-13`–`C-18`) | 26 Oct 2026 (W8) | Hall C (`C-13`–`C-18`) | `running_speed_hz`, `spectral_centroid_hz`, `rms_g` | — | New machine unseen by v1 | Include `loom_model` in v2 and collect labelled RL-9 data |
| New drive-belt supplier lot | 02 Nov 2026 (W9) | Hall A | `speed_jitter_pct`, `band_low_g2` | `kurtosis`, `running_speed_hz` | Genuine shop-floor change | Keep monitoring; model v1/v2 accurately detects `belt_slip` |

**Ruled-out change-log events:** Hall A LED panels (14 Sep), Hall C yarn change (21 Sep), HR attendance system (19 Oct), Diwali holiday (8–10 Nov), Hall B humidification service (16 Nov) — no matching feature drift or performance drop.
