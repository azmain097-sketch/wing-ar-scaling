# Week 5 Tables & Numerical Experiments

## Day 30 – Mass Breakdown at $AR = 10$ ($TR = 0.6$, $t/c = 0.12$, $\kappa = 1.0$)
Run: `size_wing(10, 0.6, 0.12)` → total mass = `4923.92 kg` (`4.92 t`), $N_{\text{star}} = 8$, $f_{\min} = 0.0292$ (`2.92%`).

| Component | Mass [kg] | Mass [t] | Share of total [%] |
| --- | --- | --- | --- |
| Covers (skins + stringers) | `4398.27` | `4.40` | `89.32%` |
| Spar webs | `322.18` | `0.32` | `6.54%` |
| Spar caps | `18.42` | `0.02` | `0.37%` |
| Ribs (Al 7010-T651) | `185.06` | `0.19` | `3.76%` |
| **Total (uncalibrated)** | **`4923.92`** | **`4.92`** | **`100.0%`** |

### Why the covers dominate (2 sentences)
1. A slender transport wing is loaded primarily in bending, and because the box height $h$ is small ($h \approx 0.108\,c$, much smaller than the box width $w = 0.50\,c$), the upper and lower covers must carry very large axial running loads $N_x = M / (w \cdot h)$ over the wide box width to avoid exceeding $\pm 3500\text{ }\mu\varepsilon$ and buckling.
2. Meanwhile, the webs carry only vertical shear (under a looser $7000\text{ }\mu\varepsilon$ shear limit and small height $h$), the spar caps are fixed at minimum gauge, and the ribs are thin ($2\text{ mm}$) secondary panels, leaving $89.3\%$ of the structural mass in the covers.

---

## Day 31 – Effect of Spanwise Zoning (`n_zones = 1, 4, 8, 40` at $AR = 10$)
Base paper (Ziakos & Cini, 2026) used **4 optimisation zones**.

| `n_zones` | Total mass [kg] | Total mass [t] | Change vs `4` zones | $N_{\text{star}}$ |
| --- | --- | --- | --- | --- |
| `1` | `7711.99` | `7.712` | `+56.6%` | `8` |
| `4` (baseline) | `4923.92` | `4.924` | `0.0%` | `8` |
| `8` | `4495.23` | `4.495` | `-8.7%` | `11` |
| `40` (per-station) | `3697.25` | `3.697` | `-24.9%` | `20` |

### Conclusion
- **Why more zones reduce mass:** Inside each zone, `_zone_max` forces every station to use the **maximum** ply count needed at the inboard edge of that zone. With `n_zones = 1`, the thick root laminate is carried all the way to the wingtip (`7.71 t`). Splitting the wing into `4`, `8`, or `40` zones lets outboard sections step down closer to the local load envelope, cutting unnecessary "stair-step" material (`4.92 t` $\to$ `4.50 t` $\to$ `3.70 t`).
- **Why keep `n_zones = 4`:** It matches the base paper's 4 optimisation zones and reflects real composite manufacturing limits on ply drop-offs and tooling.

---

## Day 32 – Stringer Count Scan at $AR = 10$ ($N = 6\text{ to }20$)
Figure: `figures/stringer_scan_AR10.png`.

| $N$ (per cover) | Mass [kg] | Difference vs min (`N = 8`) |
| --- | --- | --- |
| `6` | `5074.22` | `+3.05%` |
| `7` | `4959.57` | `+0.72%` |
| **`8` ($N^*$)** | **`4923.92`** | **`0.00%`** |
| `9` | `5057.88` | `+2.72%` |
| `10` | `5257.78` | `+6.78%` |
| `11` | `5220.88` | `+6.03%` |
| `12` | `5222.87` | `+6.07%` |
| `13` | `5282.73` | `+7.29%` |
| `14` | `5075.67` | `+3.08%` |
| `15` | `4975.80` | `+1.05%` |
| `16` | `5214.25` | `+5.90%` |
| `17` | `5305.95` | `+7.76%` |
| `18` | `5244.10` | `+6.50%` |
| `19` | `5427.29` | `+10.22%` |
| `20` | `5523.29` | `+12.17%` |

### Note on flatness, noise, and comparison with Ziakos & Cini (2026)
- **Flat, multi-modal curve:** At $AR = 10$, the lightest design is $N^* = 8$ (`4923.92 kg`), matching the base paper's optimum of **8 stringers per cover** (tested across `{5, 8, 11, 15}` T-stringers per cover in Ziakos & Cini, 2026). However, the curve is flat and jagged: $N = 7$ (`+0.72%`) and $N = 15$ (`+1.05%`) are within roughly $1\%$ of $N = 8$, with a second dip between $N = 13$ and $N = 15$.
- **Why it happens:** Discrete $0.181\text{ mm}$ ply rounding combined with `_zone_max` across 4 spanwise zones creates stair-step jumps in mass, so small changes in geometry can flip $N^*$ between `~7–9` and `~14–15`. This explains why $N^*$ is noisy across designs and should be reported with uncertainty rather than as a sharp single optimum.

---

## Day 33 – Extension (c): Two T-Stringer Shapes Compared (`AR = 8–14`, `TR = 0.6`, `t/c = 0.12`)
Script: `extension_stringer_shapes_day33.py` comparing Baseline (`hw = 50 mm, bf = 35 mm`) vs Larger (`hw = 65 mm, bf = 45 mm`).

| $AR$ | Baseline mass [kg] ($N^*$, $f_{\min}$) | Larger mass [kg] ($N^*$, $f_{\min}$) | Mass diff |
| --- | --- | --- | --- |
| `8` | `3929.33` (`10`, `0.0491`) | `3818.57` (`13`, `0.0693`) | `-2.82%` |
| `10` | `4923.92` (`8`, `0.0292`) | `5181.62` (`9`, `0.0491`) | `+5.23%` |
| `12` | `6179.91` (`10`, `0.0491`) | `6141.38` (`6`, `0.0292`) | `-0.62%` |
| `14` | `7234.41` (`6`, `0.0292`) | `7383.85` (`9`, `0.0491`) | `+2.07%` |

- **Takeaway:** Both shapes give the same overall mass scaling with $AR$ (`~3.8–3.9 t` at `AR = 8` to `~7.2–7.4 t` at `AR = 14`, within `-2.8%` to `+5.2%`), while discrete `8`-ply minimum stringer gauge and 4-zone rounding shift individual $N^*$ values between `6` and `13`.
