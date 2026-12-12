# Week 9 Notes (Equations, Baselines, PySR, Regime Figure & Gate 2)

## Summary of Sessions 1–6
- **Session 1 (`fit_equations.py`, `plot_trends_w9s1.py`):** Generated `figures/trends_linear_loglog.png`; fitted Tier-1 power laws and Random Forest on `tables/results_nmin8.csv` (`mass` hold-out `R² = 0.995, MAPE = 1.1%`; `AR > 12` `R² = 0.929`, vs RF `R² = -0.442`).
- **Session 2 (`bootstrap_w9s2.py`):** Computed `B = 2000` bootstrap 95% CIs (`tables/bootstrap_exponents_w9s2.csv`); all 9 exponent intervals exclude zero; wrote interpretation of noisy `N_star`/`f_min`.
- **Session 3 (`benchmark_raymer_w9s3.py`):** Added recalibrated Raymer baselines (`C` only: `9.07%` hold-out MAPE; `C + a_AR`: `5.11%` MAPE) into `tables/benchmark_mass_w9s3.csv`.
- **Session 4 (`fit_pysr_w9s4.py`):** Installed `pysr 2.7.3` + Julia and fitted logarithmic symbolic regression (`maxsize = 10`); saved `tables/pysr_results_w9s4.csv` (PySR succeeded, giving compact `84.5 / AR` for `N*` and best `f_min` fit, while 3-param power law stays best for `mass`).
- **Session 5 (`plot_regime_w9s5.py`):** Generated `figures/regime_fmin.png` and documented `AR > 12` validity ranges in `notes/week09_results.md`.
- **Session 6 (`notes/gate2_review.md`, `notes/chapter5_results.md`):** **Gate 2 PASSED**; Results chapter drafted.

## Next Week (Week 10 – Stretch: Mission Coupling & Monte Carlo)
- Read `starter/mission.py`, justify every parameter in `PARAMS` with textbook/reference sources, and plug in your explicit mass law (`350.2 * AR^1.034 * TR^0.335 * (t/c)^-0.635`).
- Run fuel burn vs `AR`, compare **Code C (`< 36 m`, `AR <= 8.1`)** vs **Code D (`< 52 m`)** span scenarios, run `1,000–2,000` Monte Carlo samples (`sigma_fit` from hold-out residuals) for median fuel-optimal `AR` and `5–95%` band, and draft the Mission section.
