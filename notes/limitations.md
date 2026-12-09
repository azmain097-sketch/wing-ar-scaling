# Model Mechanics (Spars & Ribs) and Limitations

## How Spars and Ribs Are Modelled (`wing_mass_given_loads`)
- **Spar webs:** Two vertical CFRP webs carry the vertical shear force equally ($q_{\text{web}} = V / (2h)$). Required thickness is sized by an allowable engineering shear strain $\gamma_{\text{allow}} = 2\,\varepsilon_{\text{allow}} = 7000\text{ }\mu\varepsilon$ ($t_{\text{web}} = q_{\text{web}} / (G_{xy}\gamma_{\text{allow}})$), rounded up to whole plies (at least `n_min = 8`), and grouped into `n_zones = 4` spanwise zones.
- **Spar caps:** Four spar-cap strips (`spar_cap_width = 0.05 m`) held fixed at minimum gauge (`n_min = 8` plies) along the entire span.
- **Ribs:** Smeared aluminium (`Al 7010-T651`, $\rho_{\text{Al}} = 2810\text{ kg/m}^3$) internal panels of fixed thickness `t_rib = 2 mm`, area factor `0.7`, and constant spacing `rib_pitch = 0.75 m` ($m_{\text{rib}} = \rho_{\text{Al}} t_{\text{rib}} (0.7 w h) / L_{\text{rib}}$).

---

## Running Limitations List
1. **No spar-web shear buckling check (not implemented):** Web thickness is checked only for shear strain (`7000 με`), ignoring diagonal-tension / plate shear buckling of tall or thin webs.
2. **No stringer flange crippling check (not implemented):** T-stringers check only global Euler column buckling over the rib pitch, omitting local crippling of the free flange (`bf`) and web (`hw`).
3. **No torsion or twisting loads:** Wing-box shear flows from aerodynamic pitching moment or engine/aileron torque, and torsional stiffness / divergence / flutter constraints, are omitted.
4. **Fixed stringer cross-section:** T-stringer dimensions (`hw = 50 mm`, `bf = 35 mm`) are placeholders held fixed across all aspect ratios and stations rather than being co-optimised.
5. **Smeared laminate ignoring stacking sequence:** Skins, stringers, and webs share the same thickness-averaged `50/40/10` IM7/8552 properties; ply drop-off rules, stacking-order bending stiffness $[D]$, and manufacturing symmetry constraints are omitted.
6. **Minimum-gauge spar caps and fixed rib thickness:** Spar caps are fixed at `8` plies and ribs are smeared with constant `2 mm` thickness rather than sized by crush/brazing or discrete rib-cap loads.
7. **Linear static load model with fixed wing loading and placeholder masses:** Uses Schrenk lift and fixed `W/S = 6000 N/m²` with placeholder fuel (`0.20`), trailing-edge (`0.03`), and engine masses; no aeroelastic load redistribution or dynamic gust analysis.
8. **Global calibration factor $\kappa$:** One scalar multiplier absorbs omitted secondary structure, joints, fasteners, and cutouts rather than modelling those components physically.
9. **Discretisation sensitivity of $f_{\min}$ and $N^*$:** On a `40`-station grid, `n_s_req <= n_min` steps in `~2%` jumps, and discrete `0.181 mm` ply increments + `4`-zone maxing produce a flat, multi-modal stringer optimum (`N = 7, 8, 15` within `~1%` at `AR = 10`). Using `n_stations = 100+` is needed when resolving $f_{\min}$ smoothly.
10. **Uncoupled aerodynamics and mission model:** Structural sizing holds `W/S = 6000 N/m²` fixed without aeroelastic wing twist, flutter, or two-way MTOW closure inside the sizing dataset.
