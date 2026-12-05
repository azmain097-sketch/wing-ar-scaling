# One-Page Thesis Plan (12-Week Schedule)

**Title:** Aspect-Ratio Scaling Laws for Stringer Count and Minimum-Gauge Regimes in Composite Transport Wing Boxes: Reduced-Order Sizing, Symbolic Regression, and the Fuel-Optimal Aspect Ratio  
**Student:** Azmi (ID: 25052014) | **Institution:** UCASM | **Duration:** 12 Weeks (Dec 2026 – Feb 2027)  
**Base Paper:** Ziakos & Cini (2026), *Engineering Proceedings*, 133, 114  

---

## Research Questions (in plain words)
1. **RQ1 (Structural scaling):** As a composite wing gets longer and thinner in planform ($AR$ from $8$ to $14$ at fixed $S = 160\text{ m}^2$, $TR = 0.3\text{–}0.6$, $t/c = 0.10\text{–}0.14$), how many stringers ($N_{\text{str}}^*$) give the lightest cover, and how much of the skin area ($f_{\min}$) stays at minimum ply thickness?
2. **RQ2 (Explicit equations):** Can simple power-law fits and symbolic regression (PySR) predict structural mass, $N_{\text{str}}^*$, and $f_{\min}$ accurately on held-out and extrapolated ($AR > 12$) wings, and how do they compare with a Random Forest and a recalibrated Raymer/Torenbeek formula?
3. **RQ3 (Minimum-gauge regime):** How does the minimum-gauge regime metric behave across $AR = 8\text{–}14$ when the allowed minimum thickness changes ($4, 8, 12$ plies)?
4. **RQ4 (Stretch — fuel-optimal AR):** Feeding the mass law into a Breguet range model, which $AR$ gives the lowest fuel burn, how wide is its Monte Carlo band, and how do Code C ($36\text{ m}$) / Code D ($52\text{ m}$) span limits restrict it?

---

## 12-Week Calendar & Three Gates
| Weeks | Phase | Key Deliverable |
| --- | --- | --- |
| 1–2 | Foundations & geometry | VS Code/GitHub, base-paper notes, `geometry.py`, unit tests |
| 3–5 | Loads, materials, sizing | `loads.py` (Schrenk V/M), `materials.py` (CLT), cover/spar/rib sizing |
| **6** | **Sizing loop & calibration (Gate 1)** | `size_wing` working for $AR\ 8\text{–}14$, hand check $\le 1\%$, $\kappa$ frozen (Plan B: `simple=True`) |
| 7–8 | Verification & dataset | Trend checks, robustness study, 200–300 LHS designs (+ 4/12-ply subset) |
| **9** | **Equations & baselines (Gate 2)** | Power laws, PySR attempt, Random Forest, Raymer/Torenbeek, regime figure |
| 10 | Stretch or core completion | Mission/Monte Carlo fuel-optimal $AR$ (only if Gate 2 passes; else finish core) |
| **11** | **Full draft (Gate 3)** | Complete draft with limitations sent to supervisor |
| 12 | Revision & defence | Final polish, open GitHub release, slides, viva drill, submission |

---

## Agreed Scope & Cut List
- **Core (must finish):** Tested sizing tool (or Plan B `simple=True`), honest calibration & limitations, 200–300 design dataset (+ 50-design 4/12-ply subset), power laws + Random Forest with hold-out & extrapolation tests, minimum-gauge sensitivity figure, open GitHub repo.
- **Should do:** PySR symbolic regression attempt, recalibrated Raymer/Torenbeek baseline, assumption-robustness study, supervisor-agreed regime metric.
- **Stretch (only if Gate 2 passes by Week 9):** One-way Breguet mission model, Code C/D span scenarios, Monte Carlo fuel-optimal $AR$ (otherwise moved to *Future Work*).

## Supervisor Meeting Questions
1. Is the 12-week submission deadline fixed?
2. What thesis format, word count, and referencing style (e.g., APA 7) are required?
3. What are the college rules on AI-assisted code/text and how should the Appendix B log be declared?
4. What does the defence look like, and are the proposal + v2 roadmap accepted as the agreed scope?
