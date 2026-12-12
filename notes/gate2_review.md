# Gate 2 Review (End of Week 9 — Session 6)

**Decision:** **PASS — Proceed to the Week 10 Stretch Goal (Breguet mission coupling, Code C/D span scenarios, and Monte Carlo fuel-optimal $AR$).**

## Gate 2 Checklist

| Criterion | Status | Evidence |
| --- | --- | --- |
| Data set built (`200–300` designs + `50`-design `4/12`-ply subset) | **PASS** | `tables/results_nmin8.csv` (`250` designs, `100%` converged), `tables/results_nmin4.csv` (`50`), `tables/results_nmin12.csv` (`50`), `tables/splits_nmin8.csv`, `notes/data_dictionary.md`, `notes/data_chapter.md`. |
| Equations and hold-out numbers for `mass`, `Nstr*`, and `fmin` exist | **PASS** | Tier-1 power laws + `B = 2000` bootstrap 95% CIs (`fit_equations.py`, `bootstrap_w9s2.py`), Random Forest, Recalibrated Raymer (`benchmark_raymer_w9s3.py`), and PySR symbolic regression (`fit_pysr_w9s4.py`) all run with `80/20` hold-out and `AR > 12` extrapolation metrics recorded. |
| Minimum-gauge sensitivity figure exists | **PASS** | `figures/regime_fmin.png` (`plot_regime_w9s5.py`) and `figures/trends_linear_loglog.png` (`plot_trends_w9s1.py`). |

## Key Core & Should-Do Summary at Gate 2
- **Core deliverables complete:** Sizing tool (`v1.0`, `13/13` tests passing), calibration & limitations, `250 + 50 + 50` datasets, power laws + RF + hold-out & extrapolation tests, sensitivity figure.
- **Should-do deliverables complete:** Assumption-robustness study (`a = 1.048–1.078`), recalibrated Raymer baseline, PySR symbolic regression equations (`maxsize = 10`), and operational RQ3 regime metric (`f_min` vs `AR` at `4/8/12` plies + `f_min < 5%`).
- **Next:** Week 10 (`mission.py`: justified transport mission parameters, explicit mass law, Code C/D span scenarios, and 1,000–2,000 sample Monte Carlo).
