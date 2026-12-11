# Data Dictionary (`wing-ar-scaling` Week 8 Datasets)

## Generation Metadata
- **Sizing tool version:** `v1.0` (`geometry.py`, `loads.py`, `materials.py`, `sizing.py`; generated at commit `44fd2cf` / `v1.0-4-g44fd2cf`)
- **Generator script:** `run_dataset.py` (`make_splits_w8s4.py` for split table)
- **Random seeds:** Latin Hypercube `seed = 42` (`scipy.stats.qmc.LatinHypercube(d=3, seed=42)`); 80/20 hold-out split `random_state = 42`
- **Fixed settings:** Planform area $S = 160.0\text{ m}^2$, calibration multiplier `KAPPA = 2.6`, spanwise grid `N_STATIONS = 100`, `n_zones = 4`, ply mix `(0.5, 0.4, 0.1)`, $W/S = 6000\text{ N/m}^2$

## Dataset Files
| File | Rows | Minimum gauge (`n_min`) | Purpose |
| --- | --- | --- | --- |
| `tables/results_nmin8.csv` | `250` | `8` plies (`1.448 mm`) | Primary baseline dataset for scaling laws, baselines, and hold-out/extrapolation tests |
| `tables/results_nmin4.csv` | `50` | `4` plies (`0.724 mm`) | Minimum-gauge sensitivity subset (thinner gauge) |
| `tables/results_nmin12.csv` | `50` | `12` plies (`2.172 mm`) | Minimum-gauge sensitivity subset (thicker gauge) |
| `tables/splits_nmin8.csv` | `250` | `8` plies | Precomputed `holdout_split` (`200/50`) and `extrap_split` (`166/84`) labels |

## Column Definitions
| Column | Type | Unit | Range / Values | Meaning |
| --- | --- | --- | --- | --- |
| `AR` | float | dimensionless | `[8.0, 14.0]` | Wing aspect ratio ($b^2 / S$); LHS input |
| `TR` | float | dimensionless | `[0.3, 0.6]` | Taper ratio ($c_{\text{tip}} / c_{\text{root}}$); LHS input |
| `tc` | float | dimensionless | `[0.10, 0.14]` | Airfoil thickness-to-chord ratio ($t/c$); LHS input |
| `mass` | float | `kg` | `7313.13 – 17414.48` | Calibrated structural wing-box mass for both wings ($\kappa = 2.6$) |
| `N_star` | int | count / cover | `6 – 17` | Lightest feasible stringer count per cover in `N ∈ [6, 20]` |
| `f_min` | float | area fraction (`0–1`) | `0.0074 – 0.0898` | Pre-zoning cover-area share where required skin plies $\le n_{\min}$ |
| `converged` | bool | — | `True / False` | Whether weight-relief loop converged within `1%` inside `60` iterations (`100% True`) |
| `n_min` | int | plies | `4, 8, 12` | Minimum allowed skin ply count (`0.181 mm` per ply) |
| `ok` | bool | — | `True / False` | Whether `size_wing` completed without error (`100% True`) |
| `err` | str | — | empty (`NaN` on read) | Error message if `ok == False` |
| `design_id` | int | index | `0 – 249` | Zero-based row index in `results_nmin8.csv` (`splits_nmin8.csv` only) |
| `holdout_split` | str | — | `train` (`200`) / `test` (`50`) | `80/20` random split (`random_state = 42`, `splits_nmin8.csv` only) |
| `extrap_split` | str | — | `train` (`166`) / `test` (`84`) | Extrapolation split: `AR <= 12` vs `AR > 12` (`splits_nmin8.csv` only) |
