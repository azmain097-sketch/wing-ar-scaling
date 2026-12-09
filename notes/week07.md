# Week 7 Notes (Verification & Honest Validation — Tag `v1.0`)

## Summary of Sessions 1–5
- **Session 1 (`tests/test_sizing.py`):** Expanded suite to **13 passing tests** (plus all **8 starter tests** passing), explicitly checking the 41% station hand calc (`0.0046%`), monotonic calibrated mass across `AR = 8–14`, and ply-level minimum gauge (`4, 8, 12` plies).
- **Session 2 (`verify_trends_w7s2.py`):** Honest base-paper trend table at `AR = 10`: stringer optimum near `8` (**Matched**: `8` at $\kappa=1.0$, `9` at $\kappa=2.6$), rib count `22–31` (**Partly matched**: `2.59%` spread for `25–31`, infeasible at `22`), front spar `10–25%` (**Not matched**: fixed $h$ and no torsion).
- **Session 3 (`robustness_w7s3.py`):** Across `30` LHS designs per perturbation (`k_h`, stringer `-10%/+20%`, `fuel_frac`), $\text{mass} \propto AR^a$ exponent stays tightly in `1.048–1.078` ($\Delta a \le +0.031$), while `-20%` stringer cuts stiffness by `49%` (`0/30` feasible).
- **Session 4 (`notes/week07_verification.md`):** Evaluated Options (a), (b), (c) and selected `f_min` vs `AR` (`4, 8, 12` plies) + operational `f_min < 5%` boundary (`AR ~ 10–11` at `8` plies) for supervisor sign-off.
- **Session 5 (`notes/chapter4_verification.md`):** Timed `100` LHS designs (`0.512 s` total = `0.0051 s/design`, `99/100` converged), drafted Chapter 4 (Verification), and tagged **`v1.0`**.

## Next Week (Week 8 – Data Generation & Quality Control)
- Copy/adapt `run_dataset.py` with `KAPPA = 2.6` and `n_stations = 100` (check `20`-row test first, then `250` designs at `8` plies + `50` each at `4` and `12` plies).
- Run QC checks (no NaNs, convergence rate, histograms & pair plots, outlier check).
- Save `80/20` hold-out split (`seed=42`) and `AR <= 12` vs `AR > 12` extrapolation split.
- Write data dictionary and Data chapter.
