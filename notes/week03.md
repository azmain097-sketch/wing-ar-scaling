# Week 3 Notes (Days 15–21)

## What I Built & Verified
- **`loads.py`:** Implemented `schrenk_lift`, `shear_moment`, `net_load_case`, and `ultimate_loads` (matching `starter/loads.py` with `0.0` numerical difference).
- **`tests/test_loads.py`:** Added 3 load tests (`test_schrenk_lift_integrates_to_weight` `0.077%` error, `test_uniform_cantilever` `20000.0 N` / `200000.0 N m`, `test_elliptic_root_moment` ratio `0.9967` at `n=40` and `0.9999` at `n=400`). `python -m pytest -v` passes all **5 tests** in `0.64 s`.
- **`notes/assumptions.md`:** Documented all 12 parameters in `DEFAULT_LOADS` (`WS = 6000 N/m²`, `+2.5g / -1.0g / 1.5`, fuel span `0.70 s`, and placeholders for `fuel_frac`, `te_frac`, and engine masses/positions).
- **`plot_loads.py` & `figures/loads.png`:** Plotted ultimate shear (`V[0] = 1.077 MN`) and bending moment (`M[0] = 10.288 MN·m`) for an `11.7 t` reference wing (`AR = 10`).
- **Sensitivity mini-experiment:** Lowering `fuel_frac` from `0.20` to `0.10` increased root bending moment from `10.2885 MN·m` to `11.4206 MN·m` (`+11.00%`).
- **`notes/method_a.md`:** Drafted 1 page of thesis text covering Method A (geometry & loads equations, assumptions, sensitivity, and tests).

## What Was Challenging / Key Takeaways
- Learned not to click VS Code's Run ▶ button directly on `tests/test_*.py` files—always run `python -m pytest -v` from the project root terminal.
- Saw directly how fuel inside the wing box relieves bending moment (`+11%` root moment jump when fuel fraction is halved).

## Next Week (Week 4 – Laminate Model & Cover Sizing)
- Build `materials.py` (`qbar`, `smeared_Q`, `laminate_props`, isotropic buckling check = `4`).
- Plot cover running load `N_x = M / (w * h)`, read `size_covers`, and hand-check one station within `1%`.
- Draft Method B (`notes/method_b.md`).

---

## Day 21 – Half-Page Supervisor Update (Draft)
**Subject:** Week 3 Progress Update — Loads Module & Method A Draft

Dear [Supervisor],

Here is a brief update at the end of Week 3:
- **Done:** Implemented and verified `loads.py` (Schrenk lift, tip-to-root shear/moment integration, weight relief, and `+2.5g / -1.0g` ultimate envelope), achieving `0.0` difference against the starter reference and `5/5` passing unit tests in `pytest`. Documented all 12 load parameters/placeholders in `notes/assumptions.md`, plotted the `AR = 10` ultimate shear (`1.077 MN`) and moment (`10.288 MN·m`) envelopes, tested fuel-relief sensitivity (`fuel_frac` `0.20 -> 0.10` raises root moment by `+11.00%`), and drafted Method A (Geometry & Loads).
- **Stuck / Open:** Awaiting confirmation on any preferred load-assumption sources if we replace the placeholder engine/trailing-edge masses before Week 7's robustness study.
- **Next (Week 4):** Implement the Classical Laminate Theory module (`materials.py`), verify the `50/40/10` and `60/30/10` stiffness values and isotropic buckling check (`k = 4`), hand-check one wing station within `1%`, and draft Method B.

Kind regards,  
Azmi (Student ID 25052014)
