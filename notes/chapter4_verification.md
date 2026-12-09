# Chapter 4: Verification and Honest Validation of the Sizing Tool (`v1.0`)

## 4.1 Unit Tests and Hand-Calculation Verification
The reduced-order sizing tool (`geometry.py`, `loads.py`, `materials.py`, `sizing.py`) is verified by **13 automated `pytest` unit tests** (`13 passed in 1.11 s`) plus all **8 starter-pack verification tests** (`8 passed in 0.97 s`):

| Module / Check | Analytical / Benchmark Target | Model Result | Agreement / Status |
| --- | --- | --- | --- |
| Planform geometry (`AR=10, S=160, TR=0.6`) | `b = 40.0 m`, `c_r = 5.0 m`, `c_t = 3.0 m`, area `160 m²` | Exact (`< 1e-9`), trapezoidal area `160.0 m²` | **Pass** (`< 0.1%`) |
| Schrenk lift integral | Total lift $= W$ (`960,000 N`) | `959,262.9 N` at `n = 40` | **Pass** (`0.077%` error) |
| Uniform cantilever (`s = 20 m, q = 1000 N/m`) | `V(0) = 20,000 N`, `M(0) = 200,000 N·m` | `20,000.0 N`, `200,000.0 N·m` | **Pass** (exact) |
| Elliptic root bending moment | $4 L_{\text{semi}} s / (3\pi)$ | Ratio `0.9967` (`n=40`), `0.9999` (`n=400`) | **Pass** (`0.01%` at `n=400`) |
| IM7/8552 laminate moduli | $\bar{Q}_{11}(0^\circ) \approx 159.4\text{ GPa}$; `50/40/10` $E_x \approx 92.4$, $E_y \approx 36.8$, $G_{xy} \approx 19.1\text{ GPa}$; `60/30/10` $E_x \approx 105.8\text{ GPa}$ | `159.40`, `92.40`, `36.75`, `19.08`, `105.81 GPa` | **Pass** (`< 0.2%`) |
| Isotropic plate buckling | $k_c = N_{\text{cr}} / (\pi^2 D / p^2) = 4.0$ | `4.000000000` | **Pass** (exact) |
| Cover-panel sizing at `41.0%` semi-span (`N=8`) | $t_{\text{req}} = N_x / (\varepsilon_{\text{allow}} E_x) = 12.4784\text{ mm}$ | `t_s + a = 12.4790 mm` (`53` skin + `49` stringer plies) | **Pass** (`0.0046%` diff) |
| Monotonicity & minimum gauge | Calibrated mass rises across `AR = 8–14`; plies $\ge n_{\min}$ for `n_min = 4, 8, 12` | Monotonic (`3.93–7.23 t` uncal.; `9.13–15.97 t` at $\kappa=2.58$); all plies $\ge n_{\min}$ | **Pass** |

## 4.2 Qualitative Trend Checks Against Ziakos & Cini (2026) at $AR = 10$
Three qualitative trends reported by Ziakos & Cini (2026) at $AR = 10$ were tested with $\kappa = 2.6$ (`verify_trends_w7s2.py`) and are reported honestly:

1. **Stringer optimum near eight — Matched:** The model finds $N^* = 8$ (`4923.9 kg`) uncalibrated and $N^* = 9$ (`11,668.0 kg`) at $\kappa = 2.6$, closely matching the base paper's optimum of `8` stringers per cover. The optimum is flat and multi-modal (`N = 8, 11` lie within `3.6–5.1%` at $\kappa = 2.6$, and `N = 7, 8, 15` lie within `~1%` at $\kappa = 1.0$) due to discrete `0.181 mm` ply rounding and 4-zone maxing.
2. **Rib count (`22–31`) has weak mass effect — Partly matched:** Varying rib count across `25, 28, 31` (`rib_pitch = 0.833, 0.741, 0.667 m`) changes wing mass by only `2.59%` (`11,403–11,699 kg`), matching the weak rib-count sensitivity reported in the base paper. However, reducing ribs to `22` (`rib_pitch = 0.952 m`) causes Euler column-buckling infeasibility (`ValueError`) because $P_{\text{cr}} \propto 1/L^2$ drops by `38%` on the fixed `50 × 35 mm` T-stringer capped at `90` plies.
3. **Front spar `10–25%` chord adds mass aft of `15% c` — Not matched:** In this model, moving `x_fs` from `10%` to `25% c` monotonically *reduces* mass (`11,926` → `11,668` → `11,524` → `11,378 kg`). This occurs because `geometry.py` assumes box height $h = k_h (t/c) c$ independent of `x_fs` and omits torsion: at fixed $h$, narrower box width $w$ shrinks skin pitch $p = w/(N+1)$, increasing buckling resistance without reducing depth or torsional stiffness. This is documented as a structural-geometry limitation rather than forced to match.

*Claim boundary (Appendix C):* Mass was calibrated to one base-paper value ($\sim 12.7\text{ t}$) using a single frozen multiplier $\kappa = 2.6$; this represents single-point calibration, not full finite-element validation.

## 4.3 Assumption-Robustness Study (`30` LHS Designs Each)
To test whether key modelling assumptions alter the aspect-ratio mass-scaling exponent $a$ in $\text{mass} \propto AR^a$, box height factor (`k_h = 0.8, 0.9, 1.0`), stringer dimensions (`-20%, -10%, +20%`), and fuel fraction (`0.10, 0.20, 0.30`) were varied one at a time across `30` Latin Hypercube designs (`robustness_w7s3.py`, $\kappa = 2.6$):

- Across all feasible perturbations, the fitted $AR$ exponent stays narrowly bounded within **$a \in [1.0477,\; 1.0783]$** ($\Delta a \le +0.0306$, with $R^2_{\log} = 0.9931\text{–}0.9957$), even while mean wing mass shifts from `11.125 t` to `12.880 t`.
- Shrinking T-stringer cross-section by `-20%` (`40 × 28 mm`) yields `0/30` feasible designs because stringer bending stiffness $I$ scales as $h_w^3$ ($0.8^3 = 0.512$), triggering Euler column-buckling infeasibility.

## 4.4 Regime Metric and Measured Runtime
At `n_stations = 100` and $\kappa = 2.6$, $f_{\min}$ stays between `1.14–2.68%` (`4` plies), `2.68–7.43%` (`8` plies), and `5.03–8.24%` (`12` plies), never reaching the `50%` threshold in the original proposal. Consequently, RQ3 adopts **$f_{\min}$ vs $AR$ across `4, 8, 12` plies** paired with the data-driven **$f_{\min} < 5\%$** operational boundary (crossed near $AR \approx 10\text{–}11$ at `8` plies, `TR = 0.6`, `t/c = 0.12`).

Finally, benchmarking `100` Latin Hypercube designs on the verified `v1.0` tool took **`0.512 s` total** (**`0.0051 s` per design**, `99/100` converged), confirming that generating `250–500` designs in Week 8 takes only a few seconds on a standard laptop.
