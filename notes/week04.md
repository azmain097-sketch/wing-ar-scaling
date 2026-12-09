# Week 4 Notes (Days 22–28)

## What I Built & Verified
- **`materials.py`:** Implemented IM7/8552 properties, `qbar`, `smeared_Q`, `laminate_props`, and `skin_buckling_Ncr` (`0.0` difference vs `starter/materials.py`).
  - `Qbar_11(0°) = 159.40 GPa`
  - `50/40/10`: `Ex = 92.40 GPa`, `Ey = 36.75 GPa`, `Gxy = 19.08 GPa`
  - `60/30/10`: `Ex = 105.81 GPa`, `Ey = 34.13 GPa`, `Gxy = 15.48 GPa`
- **`tests/test_materials.py` & `notes/laminate_checks.md`:** Verified smeared moduli and isotropic plate buckling coefficient ($k_c = 4.000$).
- **`plot_nx.py` & `figures/nx_cover.png`:** Plotted cover running load $N_x = M / (w \cdot h)$ for a `5 t` reference wing (`8.458 MN/m` at root, falling to `0` at tip).
- **`hand_check_day25.py` & `notes/hand_check_day25.md`:** Documented the three checks in `size_covers` (strain $\le 3500\text{ }\mu\varepsilon$, skin buckling, stringer column buckling) and hand-checked station `idx = 16` (`41.0%` semi-span, `N = 8`): `12.4784 mm` hand vs `12.4790 mm` code (`0.0046%` difference).
- **`sizing.py` (`size_covers`) & `plot_covers_day26.py` (`figures/covers_plies.png`):** Verified `0.0` diff vs starter; plotted skin & stringer plies for `N = 6, 9, 14` (`129, 124, 105` root skin plies; `8`-ply min gauge only in the outermost `~1.5 m` near tip).
- **`notes/method_b.md`:** Drafted 1 page of Method B (laminate model, cover checks, and stated simplifications).

## Key Takeaways
- Because $M(y) \to 0$ faster than $w(y) h(y)$ toward the tip, $N_x \to 0$, so minimum gauge only governs near the wingtip at `n_min = 8`.
- Adding stringers reduces skin bay width $p = w / (N + 1)$ and shifts load-carrying thickness from the skin to the stringers.

## Next Week (Week 5 – Spars, Ribs, Mass & Stringer Scan)
- Add `wing_mass_given_loads` to `sizing.py` (spar webs at `7000 με` shear strain limit, minimum-gauge spar caps, aluminium ribs).
- Start `notes/limitations.md` (`>= 5` items).
- Print `AR = 10` mass breakdown, test `n_zones = 1, 4, 8, 40`, run `N = 6..20` stringer scan, attempt one 3-hour extension (or document as not implemented), and draft Method C (`notes/method_c.md`).
