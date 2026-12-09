# Method C: Spars, Ribs, Structural Mass Total, and Stringer Scan

## C.1 Spar Webs, Spar Caps, and Aluminium Ribs (`wing_mass_given_loads`)
Once the upper and lower cover ply counts $(n_s, n_{\text{st}})$ are sized at each spanwise station, `wing_mass_given_loads` computes the remaining primary wing-box components:

1. **Spar webs:** Two vertical CFRP webs carry the vertical ultimate shear $V(y)$ equally, giving shear flow $q_{\text{web}} = V / (2h)$. Required web thickness is sized by an allowable engineering shear strain $\gamma_{\text{allow}} = 2\,\varepsilon_{\text{allow}} = 7000\text{ }\mu\varepsilon$:
   $$t_{\text{web}} = \frac{q_{\text{web}}}{G_{xy}\,\gamma_{\text{allow}}}, \qquad n_{\text{web}} = \max\!\left(n_{\min},\; \left\lceil\frac{t_{\text{web}}}{t_{\text{ply}}}\right\rceil\right)$$
   giving web mass per unit span $m_{\text{web}} = 2\,\rho_{\text{CFRP}}\, n_{\text{web}}\, t_{\text{ply}}\, h$.
2. **Spar caps:** Four corner strips of width $b_{\text{cap}} = 0.05\text{ m}$ are fixed at minimum gauge ($n_{\min} = 8$ plies), contributing $m_{\text{cap}} = 4\,\rho_{\text{CFRP}}\, b_{\text{cap}}\, n_{\min}\, t_{\text{ply}}$.
3. **Aluminium ribs:** Following the base paper's Al 7010-T651 ribs ($\rho_{\text{Al}} = 2810\text{ kg/m}^3$), internal rib mass is smeared along the span with thickness $t_{\text{rib}} = 2\text{ mm}$, area factor $0.7$, and rib pitch $L_{\text{rib}} = 0.75\text{ m}$:
   $$m_{\text{rib}} = \rho_{\text{Al}}\, t_{\text{rib}}\, (0.7\,w\,h) / L_{\text{rib}}$$

*(Plan B fallback: setting `simple=True` bypasses webs, caps, and ribs and estimates total mass as $1.30\,m_{\text{cov}}$.)*

## C.2 Spanwise Zoning, Total Mass, and Minimum-Gauge Share
To represent practical composite layup zones, ply counts $n_s$, $n_{\text{st}}$, and $n_{\text{web}}$ are held constant within `n_zones = 4` equal station groups by taking the group maximum (`_zone_max`). Total uncalibrated structural mass for both wings is integrated along the semi-span using trapezoidal quadrature, $M_{\text{wing}} = 2\,\kappa\int_0^s (m_{\text{cov}} + m_{\text{web}} + m_{\text{cap}} + m_{\text{rib}})\,dy$.

Crucially, the minimum-gauge skin-area share $f_{\min}$ is evaluated **before** zoning:
$$f_{\min} = \frac{\int_0^s w(y)\,\mathbb{I}(n_{s,\text{req}}(y) \le n_{\min})\,dy}{\int_0^s w(y)\,dy}$$
Measuring $f_{\min}$ before `_zone_max` ensures that a coarse 4-zone outer group does not hide the lightly loaded wingtip stations whose load-driven requirement falls at or below $8$ plies.

For the $AR = 10$ reference wing ($\kappa = 1.0$, $N^* = 8$), total uncalibrated mass is `4923.92 kg`, dominated by covers (`4398.27 kg`, `89.32%`), followed by webs (`322.18 kg`, `6.54%`), ribs (`185.06 kg`, `3.76%`), and caps (`18.42 kg`, `0.37%`). Increasing `n_zones` from `1` to `4`, `8`, and `40` lowers mass (`7711.99 -> 4923.92 -> 4495.23 -> 3697.25 kg`) because fewer zones force outboard stations to carry thicker inboard laminates; `4` zones is retained to match Ziakos & Cini (2026).

## C.3 Stringer Count Scan and Limitations
At converged loads, `size_wing` scans $N \in [6, 20]$ stringers per cover and selects the lightest count $N^*$. At $AR = 10$, the scan finds $N^* = 8$ (`4923.92 kg`), matching the base paper's optimum of eight. However, the curve is flat and multi-modal: $N = 7$ (`+0.72%`) and $N = 15$ (`+1.05%`) sit within roughly $1\%$ of the minimum because discrete $0.181\text{ mm}$ ply steps and 4-zone maxing create step jumps. Replacing the baseline T-stringer (`hw = 50 mm, bf = 35 mm`) with a larger section (`hw = 65 mm, bf = 45 mm`) shifts mass by `-2.82%` to `+5.23%` across $AR = 8\text{–}14$ while shuffling $N^*$ between `6` and `13`.

All ten structural, material, load, and geometric simplifications—including unimplemented spar-web shear buckling and flange crippling checks, omitted torsion, smeared laminates, and the global calibration factor $\kappa$—are documented in `notes/limitations.md`.
