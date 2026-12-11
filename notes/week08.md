# Week 8 Notes (Data Generation, QC, Splits & Data Chapter)

## Summary of Sessions 1–5
- **Session 1 (`run_dataset.py`):** Configured with frozen `KAPPA = 2.6`, `N_STATIONS = 100`, `SEED = 42`; 20-row test passed (`20/20 ok`, `20/20 converged`).
- **Session 2 (Datasets generated):**
  - `tables/results_nmin8.csv`: `250` rows (`250 ok`, `250 converged`, `0` NaNs)
  - `tables/results_nmin4.csv`: `50` rows (`50 ok`, `50 converged`, `0` NaNs)
  - `tables/results_nmin12.csv`: `50` rows (`50 ok`, `50 converged`, `0` NaNs)
- **Session 3 (`qc_dataset_w8s3.py`):** Saved `figures/qc_histograms.png` and `figures/qc_pairplot.png`; verified `0` mass IQR outliers and confirmed the `9–10` high `N*`/`f_min` tail points are valid low-AR physics (`notes/week08_data.md`).
- **Session 4 (`make_splits_w8s4.py`):** Saved `tables/splits_nmin8.csv` (`200/50` hold-out `seed=42`, `166/84` `AR<=12 / >12` extrapolation).
- **Session 5 (`notes/data_dictionary.md`, `notes/data_chapter.md`):** Completed data dictionary and Data chapter draft.

## Next Week (Week 9 – Equations, Baselines & Gate 2)
- Plot `mass`, `N_star`, and `f_min` vs `AR` (linear & log-log) and run `fit_equations.py` on `tables/results_nmin8.csv`.
- Compute bootstrap confidence intervals for power-law exponents and explain why `mass` fits tightly while `N_star`/`f_min` are noisy.
- Add recalibrated Raymer/Torenbeek formula and attempt PySR symbolic regression (`complexity <= 10`).
- Plot agreed RQ3 regime figure (`f_min` vs `AR` at `4, 8, 12` plies + `5%` line), run `AR > 12` extrapolation check, and review **Gate 2**.
