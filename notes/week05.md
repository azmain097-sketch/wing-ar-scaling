# Week 5 Notes (Days 29–35)

## What I Built & Verified
- **`sizing.py` (`wing_mass_given_loads`, `size_wing`):** Completed the full wing-box sizing module (`0.0` difference vs `starter/sizing.py`).
- **`notes/limitations.md`:** Documented spar-web, spar-cap, and aluminium-rib modelling along with 10 specific limitations (marking spar-web shear buckling and flange crippling as not implemented).
- **`notes/week05_tables.md` & `plot_stringer_scan_day32.py` (`figures/stringer_scan_AR10.png`):**
  - `AR = 10` mass breakdown (`4923.92 kg`): covers `4398.27 kg` (`89.32%`), webs `322.18 kg` (`6.54%`), ribs `185.06 kg` (`3.76%`), caps `18.42 kg` (`0.37%`).
  - `n_zones = 1, 4, 8, 40`: `7711.99 -> 4923.92 -> 4495.23 -> 3697.25 kg` (`4` zones retained to match Ziakos & Cini, 2026).
  - Stringer scan (`N = 6..20` at `AR = 10`): `N* = 8` (`4923.92 kg`), but flat and jagged (`N = 7` `+0.72%`, `N = 15` `+1.05%`).
- **`extension_stringer_shapes_day33.py` (Extension c):** Compared Baseline (`hw=50, bf=35 mm`) vs Larger (`hw=65, bf=45 mm`) T-stringers across `AR = 8–14` (`-2.82%` to `+5.23%` mass shift; `N*` jumps between `6` and `13`).
- **`notes/method_c.md`:** Drafted 1 page of Method C (webs, caps, ribs, zoning, pre-zoning `f_min`, and stringer scan).
- **`python -m pytest -v`:** `7 passed in 0.71s`.

## Key Takeaways
- Covers carry nearly `90%` of box mass because axial bending running loads $N_x = M/(w\cdot h)$ dominate over the wide, shallow wing box.
- The stringer optimum is genuinely flat (`~1%` across `N = 7, 8, 15`) due to discrete ply rounding and 4-zone maxing—an honest result to report, not a bug.

## Next Week (Week 6 – Sizing Loop, Calibration & Gate 1)
- Flowchart `size_wing` (damped relief loop → stringer scan) and run `python sizing.py`.
- Run `AR = 8–14` sweep, calibrate $\kappa$ against Ziakos & Cini (`~12.7 t`, expecting $\kappa \approx 2.6$), and freeze $\kappa$.
- Sweep minimum gauge (`4, 8, 12` plies) with `n_stations = 100`.
- Complete **Gate 1** checklist, write Method page 4 (calibration & assumptions), tag `v0.9`, and send supervisor update.
