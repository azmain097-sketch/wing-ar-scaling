# External Comparison Note — Taflan et al. (2024)

## Access Status
The full paper and wing-sizing input/mass tables of **Taflan, Smith, & Loughlan (2024)** (*"Structural sizing and mass estimation of transport aircraft wings with distributed, hydrogen, and electric propulsions"*, *The Aeronautical Journal*, 129(1333), 690–716, DOI `10.1017/aer.2024.117`) are behind the publisher paywall and could not be accessed in full. Accordingly, the optional `MAE ≤ 15%` external calibration comparison listed in the proposal's drop-first tier was **not computed**, and no unverified numbers are claimed.

## Verification and Benchmarks Conducted Instead
In place of Taflan et al. (2024), the reduced-order sizing tool and explicit scaling equations were verified through four transparent checks:
1. **Analytical & hand-calculation checks (`13/13` tests passing):** Verified Schrenk lift integration (`0.077%` error), uniform cantilever and elliptic root moment (`0.01%` at `n = 400`), IM7/8552 smeared moduli (`< 0.2%`), isotropic plate buckling (`k_c = 4.000`), and the `41%` semi-span cover-sizing hand check (`12.4784 mm` hand vs `12.4790 mm` code, `0.0046%` difference).
2. **Base-paper single-point calibration and trend audit (Ziakos & Cini, 2026):** Calibrated mass at `AR = 10` (`4.924 t` uncalibrated vs `~12.7 t` reported) using a single frozen multiplier $\kappa = 2.6$, and reported qualitative trend matches (`N*` near `8`, weak rib sensitivity across `25–31` ribs) alongside honest divergences (`22` ribs column buckling; `x_fs` aft shift).
3. **Assumption-robustness study (`30` LHS designs per perturbation):** Showed that the mass–$AR$ scaling exponent stays inside `1.048–1.078` ($\Delta a \le +0.031$) across box height (`0.8–1.0`), stringer size (`-10%/+20%`), and fuel fraction (`0.10–0.30`).
4. **Empirical and ML baselines with `AR > 12` extrapolation:** Compared the Tier-1 power law (`1.07%` hold-out MAPE, `1.90%` `AR > 12` MAPE) against Random Forest (`3.10%` / `9.31%`) and two recalibrated Raymer baselines (`9.07%` / `12.61%` constant-only; `5.11%` / `5.44%` with retuned $AR$ exponent).
