# Week 6: AR Sweep, Calibration ($\kappa$), and Minimum-Gauge Sensitivity

## Day 37 – Baseline `AR = 8–14` Sweep (`TR = 0.6`, `t/c = 0.12`, $\kappa = 1.0$)
Saved to `tables/ar_sweep_day37.csv` by `sweep_ar_day37.py`.

| $AR$ | Mass [kg] | Mass [t] | $N^*$ | $f_{\min}$ | `converged` | `iterations` |
| --- | --- | --- | --- | --- | --- | --- |
| `8` | `3929.33` | `3.9293` | `10` | `0.0491` | `False` | `60` |
| `9` | `4367.58` | `4.3676` | `12` | `0.0491` | `True` | `15` |
| `10` | `4923.92` | `4.9239` | `8` | `0.0292` | `True` | `11` |
| `11` | `5493.95` | `5.4939` | `12` | `0.0491` | `False` | `60` |
| `12` | `6179.91` | `6.1799` | `10` | `0.0491` | `True` | `14` |
| `13` | `6685.57` | `6.6856` | `6` | `0.0292` | `True` | `22` |
| `14` | `7234.41` | `7.2344` | `6` | `0.0292` | `True` | `13` |

- **Check:** Mass rises monotonically from `3.93 t` ($AR = 8$) to `7.23 t` ($AR = 14$); $N^*$ jumps across `6–12` and $f_{\min}$ alternates between `0.0292` and `0.0491` on the 40-station grid. Five of seven cases converge within `11–22` iterations (`AR = 8` and `11` hit the 60-iteration cap due to discrete ply-step chatter around the `1%` threshold).

---

## Day 38 – Calibration ($\kappa$) and Defensible Parameter Check
- **Formula:** $\kappa = \dfrac{\text{base-paper mass }(\approx 12.7\text{ t})}{\text{uncalibrated } AR=10\text{ mass }(4.9239\text{ t})} = \mathbf{2.5792 \approx 2.6}$.
- **Frozen value:** **`KAPPA = 2.6`** (kept explicit when calling `size_wing(..., kappa=2.6)` and to be frozen in `run_dataset.py` in Week 8; `DEFAULTS["kappa"] = 1.0` stays unchanged for uncalibrated unit tests).
- **What $\kappa$ means:** A single global multiplier standing in for secondary structure (leading/trailing edges, flaps, slats, fairings), joints/fasteners, cutouts, and non-optimum manufacturing mass omitted by the reduced-order primary wing-box model.
- **Weight-relief feedback & trend check:** Because `kappa` scales `m_wing` inside the load-relief loop, setting `kappa = 2.6` increases structural weight relief and gives `11.67 t` at $AR = 10$ (`N* = 9`, `f_min = 0.0491`, `converged = True`), whereas `kappa = 2.8` yields `12.58 t` (`N* = 7`, `f_min = 0.0292`). Across $AR = 8\text{–}14$, rescaling barely changes the $N^*$ (`6–13`) or $f_{\min}$ (`2.9–6.9%`) behaviour (variations lie within discrete ply-step noise).

### Can defensible single-parameter tweaks eliminate $\kappa$?
| Case at $AR = 10$ ($\kappa = 1.0$) | Uncalibrated mass [t] | $\kappa$ still needed for `12.7 t` |
| --- | --- | --- |
| Baseline (`WS=6000`, `fuel=0.20`, `k_h=0.9`, `t/c=0.12`) | `4.924` | `2.58` |
| Higher wing loading (`WS = 6500 N/m²`) | `5.294` | `2.40` |
| Lower fuel relief (`fuel_frac = 0.10`) | `5.212` | `2.44` |
| Shallower box (`k_h = 0.8`) | `5.418` | `2.34` |
| Thinner airfoil (`t/c = 0.10`) | `5.648` | `2.25` |
| All four combined | `6.930` | `1.83` |

Even pushing all four assumptions simultaneously toward heavier designs leaves $\kappa \approx 1.83$, confirming that the $\sim 2.6$ gap is structural scope (primary box vs full wing mass), not a single mis-tuned parameter. We therefore **freeze $\kappa = 2.6$** and state it honestly.

---

## Day 39 – Minimum-Gauge Sensitivity (`n_min = 4, 8, 12` plies, `n_stations = 100`, `kappa = 2.6`)
Saved to `tables/fmin_by_ar_gauge_day39.csv` by `sweep_gauge_day39.py`.

| $AR$ | $f_{\min}$ (`4` plies) | $f_{\min}$ (`8` plies) | $f_{\min}$ (`12` plies) | $N^*$ (`4 / 8 / 12`) |
| --- | --- | --- | --- | --- |
| `8` | `0.0268` | `0.0743` | `0.0824` | `12 / 14 / 10` |
| `9` | `0.0191` | `0.0582` | `0.0743` | `9 / 12 / 9` |
| `10` | `0.0268` | `0.0582` | `0.0824` | `12 / 12 / 10` |
| `11` | `0.0191` | `0.0424` | `0.0743` | `9 / 9 / 9` |
| `12` | `0.0114` | `0.0346` | `0.0582` | `7 / 7 / 7` |
| `13` | `0.0191` | `0.0268` | `0.0503` | `9 / 6 / 6` |
| `14` | `0.0114` | `0.0268` | `0.0503` | `6 / 6 / 6` |

### Note on small, noisy $f_{\min}$
- **Small values:** Even at `12` plies, $f_{\min}$ is only `5.0–8.2%`; at the baseline `8` plies it drops from `7.43%` ($AR = 8$) to `2.68%` ($AR = 14$), and at `4` plies it is `1.1–2.7%`. The `50%` boundary in the proposal's RQ3 does not occur in this model—we must agree on an alternative regime metric with the supervisor in Week 7.
- **Why $f_{\min}$ wiggles with $N^*$:** Notice how $f_{\min}$ at `4` plies bounces (`2.68% -> 1.91% -> 2.68% -> 1.91% -> 1.14% -> 1.91% -> 1.14%`) whenever $N^*$ shifts (`12 -> 9 -> 12 -> 9 -> 7 -> 9 -> 6`). When $N^*$ increases, more skin bays get narrower pitch $p = w / (N + 1)$, slightly expanding the min-gauge tip region by 1–2 stations on the 100-station grid (`~0.8%` steps).
