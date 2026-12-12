# Week 9: Explicit Scaling Equations, Baselines, and Gate 2

## Session 1 – Power-Law Fits and Random Forest Baseline (`tables/results_nmin8.csv`, $N = 250$)
Scripts: `fit_equations.py` and `plot_trends_w9s1.py` (`figures/trends_linear_loglog.png`).
Model form: $\hat{y} = C \cdot AR^{a} \cdot TR^{b} \cdot (t/c)^{c}$ fitted on log-transformed training set (`n = 200`, `random_state = 42`).

| Target | Fitted equation ($n = 200$ train) | Power law hold-out ($R^2$, MAPE) | RF hold-out ($R^2$, MAPE) | Power law `AR > 12` ($R^2$, MAPE) | RF `AR > 12` ($R^2$, MAPE) |
| --- | --- | --- | --- | --- | --- |
| **`mass` [kg]** | $350.2 \cdot AR^{1.034}\, TR^{0.335}\, (t/c)^{-0.635}$ | `0.995`, `1.1%` | `0.962`, `3.1%` | `0.929`, `1.9%` | `-0.442`, `9.3%` |
| **`N_star`** | $326.8 \cdot AR^{-1.144}\, TR^{0.162}\, (t/c)^{0.414}$ | `0.582`, `11.2%` | `0.539`, `12.2%` | `-0.594`, `10.8%` | `-0.697`, `13.6%` |
| **`f_min`** | $7.507 \cdot AR^{-1.282}\, TR^{0.493}\, (t/c)^{0.919}$ | `0.625`, `13.6%` | `0.636`, `13.4%` | `-0.005`, `12.9%` | `-0.422`, `17.4%` |

---

## Session 2 – Bootstrap 95% Confidence Intervals (`B = 2000`, `seed = 42`) and Interpretation
Script: `bootstrap_w9s2.py`; saved to `tables/bootstrap_exponents_w9s2.csv`.

| Target | $a$ ($AR$) `[95% CI]` | $b$ ($TR$) `[95% CI]` | $c$ ($t/c$) `[95% CI]` |
| --- | --- | --- | --- |
| **`mass`** | `1.034` `[1.017, 1.050]` | `0.335` `[0.321, 0.348]` | `-0.635` `[-0.660, -0.610]` |
| **`N_star`** | `-1.144` `[-1.282, -0.997]` | `0.162` `[0.063, 0.270]` | `0.414` `[0.189, 0.639]` |
| **`f_min`** | `-1.282` `[-1.439, -1.126]` | `0.493` `[0.370, 0.606]` | `0.919` `[0.662, 1.178]` |

### Interpretation Paragraph
Within this reduced-order model (`S = 160 m²`, `n_min = 8`, `KAPPA = 2.6`), structural **mass** is captured smoothly and tightly by a simple three-parameter power law ($R^2 = 0.995$, $\text{MAPE} = 1.1\%$ on hold-out; $R^2 = 0.929$, $\text{MAPE} = 1.9\%$ when extrapolating beyond $AR = 12$, where the Random Forest collapses to $R^2 = -0.442$). Its bootstrap exponents are narrow and physically transparent: mass grows slightly faster than linearly with aspect ratio ($a = 1.034\ [1.017, 1.050]$) as span and root bending moment rise, increases with higher taper ratio ($b = 0.335$) because wider outboard chords carry load farther outboard, and drops with thicker aerofoils ($c = -0.635$) because deeper wing boxes reduce cover running loads $N_x = M / (w \cdot h)$.

By contrast, **$N_{\text{star}}$** ($R^2 = 0.582$, $\text{MAPE} = 11.2\%$) and **$f_{\min}$** ($R^2 = 0.625$, $\text{MAPE} = 13.6\%$) fit much more noisily—neither meeting the proposal's $R^2 \ge 0.95$ target, and Random Forest fares no better ($R^2 = 0.539$ and $0.636$). Two model mechanisms explain why: (1) the stringer-count objective is flat and multi-modal (differences between $N = 7\text{–}15$ are only a few percent), so discrete $0.181\text{ mm}$ ply steps and 4-zone maxing cause $N^*$ to jump abruptly across integer counts (`6–17`), and (2) $f_{\min}$ is small (`2.0–8.9%`) and discretised onto `100` spanwise stations while jumping whenever $N^*$ shifts skin bay pitch $p = w / (N + 1)$. Even so, all bootstrap confidence intervals stay strictly away from zero, establishing two clear qualitative trends: both $N^*$ ($a = -1.144\ [-1.282, -0.997]$) and $f_{\min}$ ($a = -1.282\ [-1.439, -1.126]$) fall as $AR$ increases—because narrower, thicker-skinned high-$AR$ wing boxes need fewer stringers to resist buckling and carry load farther toward the tip, leaving less skin at minimum gauge.

---

## Session 3 – Three-Method Mass Benchmark (`Power Law` vs `Random Forest` vs `Recalibrated Raymer`)
Script: `benchmark_raymer_w9s3.py`; saved to `tables/benchmark_mass_w9s3.csv`.
Raymer transport basis: $AR^{0.50} (1 + TR)^{0.10} (t/c)^{-0.30}$, recalibrated on the training split (either constant $C$ only, or $C$ plus the $AR$ exponent $a$).

| Method (`mass`) | Fitted parameters (hold-out train) | Hold-out $R^2$ | Hold-out MAPE | `AR > 12` $R^2$ | `AR > 12` MAPE |
| --- | --- | --- | --- | --- | --- |
| **Power law (3-param)** | $C=350.2$, $a=1.034$, $b=0.335$, $c=-0.635$ | **`0.9948`** | **`1.07%`** | **`0.9292`** | **`1.90%`** |
| **Random Forest (300 trees)** | non-parametric | `0.9622` | `3.10%` | `-0.4418` | `9.31%` |
| **Raymer (constant only)** | $C=1874.2$, fixed $a=0.500$ | `0.6932` | `9.07%` | `-1.5185` | `12.61%` |
| **Raymer ($C + AR$ exponent)** | $C=507.9$, $a=1.047$ | `0.8909` | `5.11%` | `0.5244` | `5.44%` |

- **Benchmark takeaway:** Recalibrating only Raymer's constant keeps its shallow handbook $AR^{0.50}$ slope, giving `9.07%` hold-out MAPE and `-1.5185` $R^2$ above $AR = 12$. Tuning Raymer's $AR$ exponent recovers $a = 1.047$ (`5.11%` MAPE), yet the full 3-parameter power law still cuts error almost five-fold (`1.07%` hold-out, `1.90%` extrapolation) because it captures the stronger box-depth sensitivity $(t/c)^{-0.635}$ and taper dependence $TR^{0.335}$.

---

## Session 4 – PySR Symbolic Regression on Logarithms (`maxsize = 10`)
Script: `fit_pysr_w9s4.py` (`pysr 2.7.3` / `SymbolicRegression.jl 2.7.2`, `niterations = 50`, `random_state = 42`); saved to `tables/pysr_results_w9s4.csv`.

| Target | Best PySR equation (`maxsize = 10`, on $\ln$ inputs) | Complexity | Hold-out $R^2$, MAPE | `AR > 12` $R^2$, MAPE |
| --- | --- | --- | --- | --- |
| **`mass` [kg]** | $\ln(\text{mass}) = \ln(AR) - \dfrac{\ln(TR)}{\ln(t/c)} + 7.397$ | `7` | `0.884`, `5.1%` | `0.776`, `3.6%` |
| **`N_star`** | $\ln(N^*) = 4.436 - \ln(AR)\ \ (\approx 84.5 / AR)$ | `3` | `0.520`, `12.9%` | `0.005`, `9.1%` |
| **`f_min`** | $\ln(f_{\min}) = -\ln(AR) + \ln(TR)\,(\ln(TR) - \ln(t/c))$ | `7` | `0.631`, `12.5%` | `0.243`, `12.3%` |

- **Takeaway:** PySR installed and converged without error. Because a full 3-variable affine log-linear combination needs complexity `13`, the `maxsize = 10` cap keeps `mass` simpler (`complexity = 7`, `5.1%` MAPE) than the 3-parameter power law (`1.1%` MAPE), so the Tier-1 power law remains preferred for `mass`. Meanwhile, PySR yields ultra-compact formulas for $N^*$ ($84.5 / AR$, `complexity = 3`, improving `AR > 12` extrapolation MAPE to `9.1%`) and $f_{\min}$ (`R² = 0.631` hold-out, `R² = 0.243` extrapolation).

---

## Session 5 – Minimum-Gauge Regime Figure & Validity Ranges (`AR > 12` Extrapolation)
Figure: `figures/regime_fmin.png` (`plot_regime_w9s5.py`, `n_stations = 100`, `KAPPA = 2.6`).

| Minimum gauge (`n_min`) | Sample size | Observed `f_min` range (median) | Share `< 5%` | `f_min` $AR$ exponent |
| --- | --- | --- | --- | --- |
| `4` plies (`0.72 mm`) | `50` | `0.74%–2.96%` (`1.47%`) | `100.0%` | `-1.319` |
| `8` plies (`1.45 mm`, baseline) | `250` | `1.99%–8.93%` (`3.19%`) | `91.6%` | `-1.267` |
| `12` plies (`2.17 mm`) | `50` | `3.89%–8.98%` (`5.81%`) | `32.0%` | `-0.952` |

### Validity Ranges & Extrapolation Summary (`AR > 12` Test)
| Target / Model | Recommended model | Interpolation range (`R²`, MAPE) | Extrapolation `AR > 12` (`R²`, MAPE) | Validity & usage rule (Appendix C) |
| --- | --- | --- | --- | --- |
| **`mass` [kg]** | Tier-1 Power Law ($350.2\, AR^{1.034} TR^{0.335} (t/c)^{-0.635}$) | `AR 8–14`, `TR 0.3–0.6`, `t/c 0.10–0.14` (`0.995`, `1.1%`) | Trained `AR 8–12`, tested `12–14` (**`0.929`, `1.9%`**) | **Valid across `AR 8–14`** (within this ROM, $S = 160\text{ m}^2$, `50/40/10` mix, $\kappa = 2.6$). Do **not** extrapolate RF beyond training `AR` (`R² = -0.442`). |
| **`N_star`** | PySR (`84.5 / AR`) or Power Law | `AR 8–14` (`0.520–0.582`, `11.2–12.9%`) | `AR 12–14` (`0.005`, `9.1%` PySR; `-0.594`, `10.8%` PL) | **Trend-only (`a < 0`)** — not a point predictor; optimum is flat/multi-modal across `6–17` stringers. |
| **`f_min`** | PySR (`-ln AR + ln TR(ln TR - ln tc)`) or Power Law | `AR 8–14` (`0.625–0.631`, `12.5–13.6%`) | `AR 12–14` (`0.243`, `12.3%` PySR; `-0.005`, `12.9%` PL) | **Trend-only (`a < 0`)** — model-dependent pre-zoning area share (`2–9%` at `8` plies); use `regime_fmin.png` to show gauge sensitivity. |
