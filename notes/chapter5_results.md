# Chapter 5: Scaling Equations, Benchmarks, and Minimum-Gauge Regimes

## 5.1 Explicit Power-Law Scaling Equations and Uncertainty
Fitting $y = C \cdot AR^{a} \cdot TR^{b} \cdot (t/c)^{c}$ in log-space on the `200`-design baseline training split (`n_min = 8`, `KAPPA = 2.6`, `N_STATIONS = 100`) yields three compact scaling laws, with `2,000`-resample bootstrap `95%` confidence intervals (`bootstrap_w9s2.py`):

1. **Structural wing-box mass (`mass` [kg]):**
   $$m_{\text{wing}} = 350.2 \cdot AR^{1.034}\; TR^{0.335}\; (t/c)^{-0.635}$$
   with $a = 1.034\ [1.017, 1.050]$, $b = 0.335\ [0.321, 0.348]$, and $c = -0.635\ [-0.660, -0.610]$. Within this reduced-order model, wing-box mass grows slightly faster than linearly with $AR$, increases with higher taper ratio $TR$ (more outboard lift/chord), and decreases strongly with thicker airfoils $(t/c)$ (deeper structural box reduces cover running load $N_x = M / (w \cdot h)$).
2. **Optimal stringer count (`N_star`):**
   $$N^* = 326.8 \cdot AR^{-1.144}\; TR^{0.162}\; (t/c)^{0.414}$$
   with $a = -1.144\ [-1.282, -0.997]$, $b = 0.162\ [0.063, 0.270]$, and $c = 0.414\ [0.189, 0.639]$.
3. **Minimum-gauge skin share (`f_min`):**
   $$f_{\min} = 7.507 \cdot AR^{-1.282}\; TR^{0.493}\; (t/c)^{0.919}$$
   with $a = -1.282\ [-1.439, -1.126]$, $b = 0.493\ [0.370, 0.606]$, and $c = 0.919\ [0.662, 1.178]$.

Although $N^*$ and $f_{\min}$ show roughly ten-fold wider bootstrap intervals than `mass`, none of the nine confidence intervals cross zero. Both $N^*$ and $f_{\min}$ decline clearly with increasing $AR$: narrower, heavier-loaded high-$AR$ covers require thicker skins that naturally resist buckling with fewer stringers, leaving a smaller tip region at minimum gauge.

## 5.2 Hold-Out Accuracy, Extrapolation (`AR > 12`), and Benchmark Comparison
Across the `50`-design random hold-out set and the `84`-design `AR > 12` extrapolation test (`fit_equations.py`, `benchmark_raymer_w9s3.py`, `fit_pysr_w9s4.py`):

| Target | Method | Hold-out $R^2$ | Hold-out MAPE | `AR > 12` $R^2$ | `AR > 12` MAPE |
| --- | --- | --- | --- | --- | --- |
| **`mass`** | **Power law (3-param)** | **`0.9948`** | **`1.07%`** | **`0.9292`** | **`1.90%`** |
| `mass` | PySR (`maxsize = 10`) | `0.884` | `5.1%` | `0.776` | `3.6%` |
| `mass` | Random Forest (`300` trees) | `0.9622` | `3.10%` | `-0.4418` | `9.31%` |
| `mass` | Raymer (`C` only, fixed $AR^{0.50}$) | `0.6932` | `9.07%` | `-1.5185` | `12.61%` |
| `mass` | Raymer ($C + a_{AR}$, $a = 1.047$) | `0.8909` | `5.11%` | `0.5244` | `5.44%` |
| **`N_star`** | Power law (3-param) | `0.582` | `11.2%` | `-0.594` | `10.8%` |
| `N_star` | PySR ($\approx 84.5 / AR$, comp. `3`) | `0.520` | `12.9%` | `0.005` | `9.1%` |
| `N_star` | Random Forest (`300` trees) | `0.539` | `12.2%` | `-0.697` | `13.6%` |
| **`f_min`** | Power law (3-param) | `0.625` | `13.6%` | `-0.005` | `12.9%` |
| `f_min` | PySR (`complexity = 7`) | **`0.631`** | **`12.5%`** | **`0.243`** | **`12.3%`** |
| `f_min` | Random Forest (`300` trees) | `0.636` | `13.4%` | `-0.422` | `17.4%` |

Three key findings emerge:
1. **Mass fits cleanly and extrapolates safely:** The 3-parameter power law achieves $R^2 = 0.995$ ($\text{MAPE} = 1.07\%$) on hold-out—exceeding the proposal's $R^2 \ge 0.95, \text{MAPE} \le 5\%$ targets—and retains $R^2 = 0.929$ ($\text{MAPE} = 1.90\%$) beyond $AR = 12$. By contrast, Random Forest fails to extrapolate (`R² = -0.442`, `9.31%` MAPE) because tree leaves clamp predictions at training bounds, and Raymer's handbook $AR^{0.50}$ exponent under-predicts high-$AR$ composite mass growth (`R² = -1.519`).
2. **$N^*$ and $f_{\min}$ are trend-only descriptors:** Neither $N^*$ (`R² = 0.582`) nor $f_{\min}$ (`R² = 0.625–0.631`) reaches $R^2 \ge 0.95$ under any method (including Random Forest) because discrete `0.181 mm` plies, 4-zone maxing, and flat multi-modal stringer optima create integer step-jumps (`6–17`). Per Appendix C, these equations capture directional scaling rather than exact point values.
3. **PySR complexity trade-off:** Under the `maxsize = 10` complexity cap, PySR cannot express a full 3-variable affine log-linear combination (which requires `13` expression nodes), leaving its `mass` expression (`complexity = 7`) less accurate than the 3-parameter power law, while uncovering an even simpler `1`-variable scaling rule $N^* \approx 84.5 / AR$ (`9.1%` extrapolation MAPE) and the top hold-out/extrapolation equation for $f_{\min}$.

## 5.3 Minimum-Gauge Sensitivity and Regime Boundary
Across `n_min = 4, 8, 12` plies (`n_stations = 100`, `KAPPA = 2.6`, `figures/regime_fmin.png`), $f_{\min}$ rises smoothly with minimum gauge and falls with aspect ratio:
- **`4` plies (`0.72 mm`, $N=50$):** `0.74%–2.96%` (median `1.47%`; `100%` of designs `< 5%`).
- **`8` plies (`1.45 mm`, baseline $N=250$):** `1.99%–8.93%` (median `3.19%`; `91.6%` `< 5%`; reference wing crosses `5%` between `AR = 10` and `AR = 11`).
- **`12` plies (`2.17 mm`, $N=50$):** `3.89%–8.98%` (median `5.81%`; `32.0%` `< 5%`).

Within this reduced-order model (`S = 160 m²`, `50/40/10` ply mix, `k_h = 0.9`), minimum gauge never approaches `50%` of the wing skin; instead, it governs a small outboard tip strip (`< 9%`) that shrinks consistently as aspect ratio grows (`a_AR = -1.319, -1.267, -0.952` for `4, 8, 12` plies).
