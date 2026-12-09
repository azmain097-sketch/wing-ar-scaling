# Week 6: AR Sweep, Calibration ($\kappa$), and Minimum-Gauge Sensitivity

## Day 37 – Baseline `AR = 8–14` Sweep (`TR = 0.6`, `t/c = 0.12`, $\kappa = 1.0$)
Saved to `tables/ar_sweep_day37.csv` by `sweep_ar_day37.py`.

| $AR$ | Mass [kg] | Mass [t] | $N^*$ | $f_{\min}$ | `converged` | `iterations` |
| --- | --- | --- | --- | --- | --- | --- |
| `8` | `3929.33` | `3.9293` | `10` | `0.0491` | `False` | `60` |
| `9` | `4367.58` | `4.3676` | `12` | `0.0491` | `True` | `15` |
| `10` | `4923.92` | `4.9239` | `8` | `0.0292` | `True` | `11` |
| `11` | `5493.95` | `5.4939` | `12` | `0.0491` | `False` | `60` |
| `12` | `6179.91` | `6.1799` | `10` | `0.0491` | `True` | `14` |
| `13` | `6685.57` | `6.6856` | `6` | `0.0292` | `True` | `22` |
| `14` | `7234.41` | `7.2344` | `6` | `0.0292` | `True` | `13` |

- **Check:** Mass rises monotonically from `3.93 t` ($AR = 8$) to `7.23 t` ($AR = 14$); $N^*$ jumps across `6–12` and $f_{\min}$ alternates between `0.0292` and `0.0491` on the 40-station grid. Five of seven cases converge within `11–22` iterations (`AR = 8` and `11` hit the 60-iteration cap due to discrete ply-step chatter around the `1%` threshold).
