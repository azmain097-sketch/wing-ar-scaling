# Week 6 Notes (Days 36–42)

## What I Built & Verified
- **`notes/size_wing_flowchart.md`:** Flowchart of `size_wing` (damped relief loop → stringer scan), line-by-line output walkthrough, and Viva Drill damping explanation (`0.7 * m_wing + 0.3 * new_mass`).
- **`sweep_ar_day37.py` & `tables/ar_sweep_day37.csv`:** Baseline `AR = 8–14` sweep (`3.929 t` to `7.234 t` monotonically; `N*` in `6–12`).
- **`calibrate_kappa_day38.py` & `notes/week06_calibration.md`:** Calibrated and froze **`KAPPA = 2.6`** (`12.7 t / 4.924 t = 2.58`); checked four-parameter sensitivities (`kappa >= 1.83`) and weight-relief feedback.
- **`sweep_gauge_day39.py` & `tables/fmin_by_ar_gauge_day39.csv`:** Swept `n_min = 4, 8, 12` plies at `n_stations = 100` (`kappa = 2.6`), finding $f_{\min}$ stays between `1.14%` and `8.24%` (below the proposal's `50%` threshold).
- **`tests/test_sizing.py` & `notes/gate1_review.md`:** **Gate 1 PASSED** (`simple=False`; `8/8` starter tests + `11/11` suite tests pass; `36/36` corner designs converged; 41% station hand-checked within `0.0046%`).
- **`notes/method_d_calibration.md`:** Completed page 4 of Methods text (now 4 pages total: Methods A, B, C, and Calibration & Assumptions).

---

## Day 42 – Gate 1 Supervisor Update (Draft)
**Subject:** Gate 1 Passed (v0.9) — Week 6 Result & Week 7 Plan

Dear [Supervisor],

I have completed **Week 6** and **passed Gate 1** with the full reduced-order sizing tool (`v0.9`):
- **Gate 1 status:** `size_wing` runs cleanly across $AR = 8\text{–}14$ (`36/36` design-space corner runs converged), all `8` starter tests plus `3` custom tests (`11` total) pass in `pytest`, the 41% semi-span station matches hand calculations within `0.005%`, and four pages of Methods text (`Method A`–`Method D`) plus the assumptions/limitations logs are drafted. Plan B (`simple=True`) is not needed.
- **Calibration ($\kappa$):** Comparing the uncalibrated $AR = 10$ box (`4.92 t`) with Ziakos & Cini's `~12.7 t` wing gives a single calibration multiplier $\kappa = 2.6$ (frozen), which accounts for omitted secondary structure, joints, and non-optimum mass without changing the $N^*$ or $f_{\min}$ trends.
- **Finding for RQ3:** With `n_stations = 100` and $\kappa = 2.6$, the minimum-gauge share $f_{\min}$ ranges from `1.1–2.7%` (`4` plies), `2.7–7.4%` (`8` plies), and `5.0–8.2%` (`12` plies)—so a `50%` boundary does not occur in this model.
- **Week 7 Plan (Verification & Honest Validation):**
  1. Run base-paper trend checks at $AR = 10$ (stringer optimum near `8`, rib count `22–31`, front spar `10–25%` chord).
  2. Run the assumption-robustness study (varying box height factor `0.8/0.9/1.0`, stringer size `±20%`, fuel fraction `0.1/0.2/0.3` across 30 designs each to check stability of the mass-$AR$ exponent).
  3. Benchmark runtime for `100` designs and tag `v1.0`.
- **Decision needed in Week 7:** For RQ3, could we agree on one of these practical regime metrics: **(a)** $f_{\min}$ vs $AR$ curves at `4, 8, 12` plies, **(b)** the $AR$ where $f_{\min}$ drops below a data-driven threshold (e.g. `5%`), or **(c)** the share of skin mass at minimum gauge?

Kind regards,  
Azmi (Student ID 25052014)
