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
