# Base Paper Numbers Sheet — Ziakos & Cini (2026)

## 1. Two-Sentence Summary (Ziakos & Cini, 2026)
1. Ziakos and Cini (2026) built an automated parametric finite-element workflow to generate and optimize a composite transport wing box ($S = 160\text{ m}^2$, $AR = 10$, $TR = 0.6$) across 4 zones and 100 design variables under $+2.5g$/$-1g$ limit loads ($1.5\times$ ultimate), $\pm 3500\text{ }\mu\varepsilon$ strain limits, and buckling eigenvalues above $1.5$.
2. For that fixed outer geometry they reported an optimized mass of about $12.6\text{–}12.8\text{ t}$ (best at 8 stringers and front spar at $15\%$ chord) and fitted a Random Forest surrogate ($\text{RMSE} = 0.081$) to capture mass trends.

---

## 2. Key Numbers (from roadmap checklist — verify against Tables 1–2 & Sections 2.2–3.3)

| Parameter | Value | Notes / Where found in paper |
| --- | --- | --- |
| Wing area ($S$) | `160 m²` | |
| Aspect ratio ($AR$) | `10` | |
| Taper ratio ($TR$) | `0.6` | |
| Limit load factors | `+2.5 g` and `-1 g` | |
| Ultimate load factor | `1.5 × limit` | |
| Composite strain allowable | `±3500 με` | |
| Aluminium allowable | `343 MPa` | |
| Buckling eigenvalue limit | `> 1.5` | |
| Ply thickness | `0.181 mm` | |
| Optimisation zones | `4` | |
| Design variables | `100` | |
| Optimal stringer count | `8` | Check how stringers are counted |
| Best front spar location | `15% chord` | |
| Random Forest RMSE | `0.081` | |
| Optimised wing mass | `~12.6–12.8 t` (~`12.7 t`) | Check what components are included |

### Extra numbers marked during Pass 2 (Tables 1–2, Sections 2.2–3.3)
- Material properties ($E_1, E_2, G_{12}, \nu_{12}, \rho$):
- Thickness-to-chord ratio ($t/c$), if reported:
- Stringer / rib / spar details:
- MTOW / wing loading / fuel mass:

---

## 3. Three Things I Did Not Understand
1. What does the reported ~12.6–12.8 t optimised wing mass actually include?
2. How are the 8 optimal stringers counted, and what drives the buckling eigenvalue > 1.5?
3. How are the 4 optimisation zones and 100 design variables defined?
