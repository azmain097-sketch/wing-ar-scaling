# Week 7: Verification & Honest Validation

## Session 2 – Base-Paper Trend Checks at $AR = 10$ ($TR = 0.6$, $t/c = 0.12$)
Script: `verify_trends_w7s2.py` (using frozen `KAPPA = 2.6`, plus `kappa = 1.0` check for stringer count).

| Base-paper trend ($AR = 10$) | Observed model result | Verdict | Physical / model reason |
| --- | --- | --- | --- |
| **(a) Stringer optimum near `8`** | `N* = 8` (`4923.9 kg`) at `kappa = 1.0`; `N* = 9` (`11668.0 kg`) at `kappa = 2.6` (with `N = 8, 11` within `3.6–5.1%`). | **Matched** | Balances skin buckling (`p = w/(N+1)`) against added stringer weight; discrete plies & 4 zones keep the optimum flat near `8–9`. |
| **(b) Rib count `22–31` has small effect** (`rib_pitch = 20 / (ribs - 1)`) | For `25, 28, 31` ribs (`pitch = 0.833, 0.741, 0.667 m`), mass varies by only `2.59%` (`11,403–11,699 kg`, `N* = 9`). At `22` ribs (`pitch = 0.952 m`), `size_covers` raises `ValueError` (infeasible). | **Partly matched** | Matches weak sensitivity (`2.6%`) across `25–31` ribs, but `22` ribs exceeds Euler column buckling (`P_cr ∝ 1/L^2`) for the fixed `50 × 35 mm` T-stringer capped at `90` plies. |
| **(c) Front spar `10–25%` chord gives extra mass beyond `15% c`** | Mass *decreases* monotonically as `x_fs` moves aft (`11,926 kg` at `10%` → `11,668 kg` at `15%` → `11,524 kg` at `20%` → `11,378 kg` at `25%`). | **Not matched** | `geometry.py` holds box height `h = k_h*(t/c)*c` independent of `x_fs` and omits torsion. With fixed `h`, narrowing `w` shrinks bay pitch `p = w/(N+1)` and improves skin buckling while total axial force `M/h` is unchanged—an explicit limitation of constant-height, zero-torsion box geometry. |

---

## Session 3 – Assumption-Robustness Study (`30` LHS Designs Each, `kappa = 2.6`)
Script: `robustness_w7s3.py`; table saved in `tables/robustness_w7s3.csv`. Power-law fit: $\ln(\text{mass}) = c_0 + a\ln(AR) + b\ln(TR) + c\ln(t/c)$.

| Assumption varied | Feasible (`n_ok`) | Exponent $a$ ($AR$) | $\Delta a$ vs baseline | $R^2_{\log}$ | Mean mass [t] |
| --- | --- | --- | --- | --- | --- |
| **Baseline** (`k_h=0.9`, `50×35 mm`, `fuel=0.20`) | `30 / 30` | `1.0477` | `0.0000` | `0.9931` | `11.914` |
| Box height `k_h = 0.8` | `30 / 30` | `1.0548` | `+0.0071` | `0.9953` | `12.880` |
| Box height `k_h = 1.0` | `30 / 30` | `1.0745` | `+0.0268` | `0.9956` | `11.125` |
| Stringer `-20%` (`40 × 28 mm`) | `0 / 30` | `—` | `—` | `—` | `—` (column buckling fails) |
| Stringer `-10%` (`45 × 31.5 mm`) | `30 / 30` | `1.0546` | `+0.0069` | `0.9957` | `11.867` |
| Stringer `+20%` (`60 × 42 mm`) | `30 / 30` | `1.0681` | `+0.0204` | `0.9942` | `12.002` |
| Fuel fraction `0.10` | `30 / 30` | `1.0783` | `+0.0306` | `0.9954` | `12.540` |
| Fuel fraction `0.30` | `30 / 30` | `1.0707` | `+0.0230` | `0.9931` | `11.169` |

### Key Finding
- **Scaling exponent robustness:** Across all feasible perturbations (`k_h`, stringer size `-10% / +20%`, and `fuel_frac`), the mass–$AR$ exponent $a$ stays within **`1.048 – 1.078`** (moving by at most **`+0.031`**, $< 3\%$), even while absolute wing mass shifts between `11.13 t` and `12.88 t`.
- **Feasibility boundary on stringer size:** Cutting T-stringer dimensions by `-20%` (`40 × 28 mm`) cuts Euler column stiffness $I$ by $0.8^3 = 0.512$, making all `30` designs infeasible under the `90`-ply stringer cap.

---

## Session 4 – RQ3 Regime Metric Options (To Agree With Supervisor)
Because the `50%` minimum-gauge boundary does not occur (`f_min <= 8.24%` even at `12` plies), we evaluated the three roadmap options on the calibrated model (`n_stations = 100`, `kappa = 2.6`, `TR = 0.6`, `t/c = 0.12`):

| Option | Measured values across `AR = 8–14` | Assessment |
| --- | --- | --- |
| **(a) `f_min` vs `AR` for `4, 8, 12` plies** | `4` plies: `2.68% -> 1.14%`; `8` plies: `7.43% -> 2.68%`; `12` plies: `8.24% -> 5.03%` | **Recommended primary metric** — directly matches the Week 8 dataset (`n_min = 4, 8, 12`) and shows clear separation between gauges. |
| **(b) `AR` where `f_min` drops below a data-driven threshold (e.g. `5%`)** | At `8` plies: `f_min = 5.82%` (`AR = 10`) drops to `4.24%` (`AR = 11`) | **Recommended companion boundary** — gives a clean operational threshold (`f_min < 5%` near `AR ≈ 10.5`) replacing the unreachable `50%` target. |
| **(c) Share of skin mass at minimum gauge** | At `8` plies: `1.49%` (`AR = 8`) → `0.90%` (`AR = 10`) → `0.38%` (`AR = 12`) → `0.25%` (`AR = 14`) | Too small (`< 1.5%`) and discrete-step noisy to serve as a primary regression target. |

### Proposed Supervisor Sign-Off Wording
> **Proposed RQ3 Regime Metric:** Replace the unreachable `f_min < 50%` boundary with **(a) `f_min` vs `AR` curves at `4, 8, 12` plies**, together with **(b) the operational `f_min < 5%` boundary** (around $AR \approx 10\text{–}11$ at baseline `8` plies, `TR = 0.6`, `t/c = 0.12`), stated explicitly as model-dependent per Appendix C.
> *(Status: ready for supervisor confirmation — update once confirmed.)*
