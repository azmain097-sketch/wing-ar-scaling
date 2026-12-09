# Model Assumptions

Track every modelling assumption and placeholder here (and its justification or source as you refine it).

## Geometry (Week 2)
- **Box height:** `h = k_h * (t/c) * local chord`, with `k_h = 0.9` — *Box height = 0.9 × (t/c) × local chord (assumption, to be refined).*
- **Spar locations (reference):** front spar at `x_fs = 0.15` (`15%` chord) and rear spar at `x_rs = 0.65` (`65%` chord), giving box width `w = 0.50 * c`.

## Loads (`DEFAULT_LOADS`, Week 3)
| Parameter | Starter value | Meaning | Reason / Source |
| --- | --- | --- | --- |
| `WS` | `6000.0 N/m²` | Wing loading ($MTOW \cdot g / S$), held fixed | Typical transport wing loading (~5,500–6,500 N/m², roadmap Day 18) |
| `fuel_frac` | `0.20` | Wing-box fuel mass / MTOW (both wings) | placeholder (varied in Day 20 & Week 7 sensitivity) |
| `fuel_span_frac` | `0.70` | Outer edge of fuel tank as fraction of semi-span $s$ | Base paper / Proposal Section 5.4 (fuel up to 70% semi-span) |
| `te_frac` | `0.03` | Trailing-edge + high-lift mass / MTOW (both wings) | placeholder |
| `turboprop_mass` | `1500.0 kg` | Inboard turboprop mass per semi-wing | placeholder (distributed-propulsion layout in base paper) |
| `turboprop_pos` | `0.30` | Inboard turboprop spanwise position ($y / s$) | placeholder |
| `motor_mass` | `200.0 kg` | Mass per outboard electric motor | placeholder |
| `n_motors` | `5` | Number of outboard electric motors per semi-wing | placeholder |
| `motor_pos` | `(0.45, 0.95)` | Spanwise range ($y / s$) of outboard motors | placeholder |
| `n_limit_pos` | `+2.5 g` | Positive limit manoeuvre load factor | Ziakos & Cini (2026) |
| `n_limit_neg` | `-1.0 g` | Negative limit manoeuvre load factor | Ziakos & Cini (2026) |
| `ult` | `1.5` | Ultimate-to-limit load multiplier | Ziakos & Cini (2026) / CS-25 |

## Calibration (Week 6)
- **Frozen global mass multiplier:** `KAPPA = 2.6` (from `12.7 t / 4.924 t = 2.58`; represents secondary structure, joints/fasteners, and non-optimum weight omitted from the primary wing box). Keep `DEFAULTS["kappa"] = 1.0` for unit tests and pass `kappa=2.6` for calibrated sweeps and dataset generation.
