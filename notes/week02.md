# Week 2 Notes (Days 8–14)

## What I Built & Verified (Days 8–12)
- `geometry.py`: computes `b`, `s`, `c_root`, `c_tip`, `y`, `c`, `w`, `h` at 40 stations (`40.0`, `5.0`, `3.0`, area `160.0 m²`).
- `tests/test_geometry.py` + `pytest.ini`: `python -m pytest` passes `2 passed in 0.70s`.
- `geometry_plots_tables.py`: saved `figures/geometry.png` and `tables/geometry_AR10.csv`.
- `warmup_vm.py`: tip-to-root `shear_moment` verified against hand calculation (`V[0] = 20000.0 N`, `M[0] = 200000.0 N·m`).
- `notes/assumptions.md`: started with box-height (`0.9 × t/c × c`) and spar-location (`15%`, `65%`) assumptions.
- `notes/one_page_plan.md` & `tables/literature_table.csv`: supervisor plan ready and 12 literature rows completed (including DOIs for the six `†` papers).

---

## Day 13 – Structures Reading (2 hours)
Read **1 hour on thin-plate buckling** (Megson / MIT OCW) and **1 hour on Classical Laminate Theory (CLT)** (Jones / MIT OCW), focusing on:
1. Why a thin compressed plate between stringers buckles at $N_{\text{cr}} \propto (t/p)^2$ (and why an isotropic plate gives buckling coefficient $k_c = 4$).
2. How ply-angle rotation $\bar{Q}(\theta)$ turns $0^\circ / \pm 45^\circ / 90^\circ$ plies into an effective smeared stiffness $E_x, E_y, G_{xy}$, and how bending stiffness $D = t^3 \bar{Q}/12$ ignores stacking order when smeared.

### Three Questions for Check-In (edit/add your own after reading)
1. Why does smearing a $50/40/10$ laminate overestimate or underestimate buckling compared with stacking $45^\circ$ plies on the outside?
2. How does stringer spacing $p$ trade skin buckling resistance ($N_{\text{cr}} \propto 1/p^2$) against added stringer mass?
3. What is the difference between local skin buckling between stringers and Euler column buckling of a stringer over the rib pitch?

---

## Day 14 – Half-Page Supervisor Update (Draft)
**Subject:** Week 2 Progress Update — Composite Wing-Box AR Scaling Thesis

Dear [Supervisor],

Here is a brief update at the end of Week 2:
- **Done:** Set up the Python/GitHub repository (`wing-ar-scaling`), built and unit-tested `geometry.py` (`2 passed` in `pytest`), verified tip-to-root shear and bending moment integration (`warmup_vm.py`) against hand calculations, extracted and ran the starter pack (`AR = 10` baseline ~4.9 t, runtime ~0.01 s), drafted the one-page scope plan, and built a 12-paper literature table.
- **Stuck / Questions:** Need your confirmation on (1) the fixed 12-week deadline and APA 7 / AI-declaration rules, and (2) three details from Ziakos & Cini (2026) (what the ~12.7 t mass includes, how stringers are counted, and the 4-zone variable definitions).
- **Next (Week 3):** Implement `loads.py` (Schrenk lift, weight relief, ultimate shear & moment envelopes), document every placeholder load assumption, and draft Method A (geometry and loads).

Kind regards,  
Azmi (Student ID 25052014)

---

## Week 2 Writing Task – Introduction Bullet Points
- **Problem:** High aspect ratio ($AR = b^2/S$) lowers induced drag and fuel burn, but increases root bending moment and wing structural weight.
- **Gap:** Traditional empirical formulas (Raymer, Torenbeek) extrapolate poorly past $AR \approx 8\text{–}11$; commercial FEM (Ziakos & Cini, 2026) is heavy and fixed at $AR = 10$; ML surrogates (Random Forest) are black boxes.
- **Approach:** Open-source Python reduced-order wing-box sizing tool (Schrenk loads + CLT + closed-form strength/buckling) across $S = 160\text{ m}^2$, $AR = 8\text{–}14$, $TR = 0.3\text{–}0.6$, $t/c = 0.10\text{–}0.14$.
- **Outputs:** Explicit scaling laws (power laws & PySR attempt) for structural mass, optimal stringer count $N_{\text{str}}^*$, and minimum-gauge skin share $f_{\min}$, benchmarked against Random Forest and Raymer/Torenbeek (plus stretch Breguet fuel-optimal $AR$ with Code C/D span limits).
