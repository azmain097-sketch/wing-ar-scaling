# Method B: Laminate Stiffness Model and Cover-Panel Sizing

## B.1 Smeared Classical Laminate Theory Model (`materials.py`)
The composite wing-box skins and stringers are modelled as IM7/8552 CFRP using ply properties from Ziakos & Cini (2026, Table 2): $E_1 = 158.51\text{ GPa}$, $E_2 = 8.96\text{ GPa}$, $G_{12} = 4.68\text{ GPa}$, $\nu_{12} = 0.315$, ply thickness $t_{\text{ply}} = 0.181\text{ mm}$, $\rho_{\text{CFRP}} = 1590\text{ kg/m}^3$, and ultimate strain allowable $\varepsilon_{\text{allow}} = \pm 3500\text{ }\mu\varepsilon$. Under plane stress, the $0^\circ$ reduced stiffness matrix $[Q]$ has $\nu_{21} = \nu_{12} E_2 / E_1$, $Q_{11} = E_1 / (1 - \nu_{12}\nu_{21})$, $Q_{22} = E_2 / (1 - \nu_{12}\nu_{21})$, $Q_{12} = \nu_{12} E_2 / (1 - \nu_{12}\nu_{21})$, and $Q_{66} = G_{12}$.

For any ply oriented at angle $\theta$ ($m = \cos\theta$, $n = \sin\theta$), the transformed stiffness $[\bar{Q}(\theta)]$ is:
$$\bar{Q}_{11} = Q_{11}m^4 + 2(Q_{12}+2Q_{66})m^2n^2 + Q_{22}n^4, \qquad \bar{Q}_{22} = Q_{11}n^4 + 2(Q_{12}+2Q_{66})m^2n^2 + Q_{22}m^4$$
$$\bar{Q}_{12} = (Q_{11}+Q_{22}-4Q_{66})m^2n^2 + Q_{12}(m^4+n^4), \qquad \bar{Q}_{66} = (Q_{11}+Q_{22}-2Q_{12}-2Q_{66})m^2n^2 + Q_{66}(m^4+n^4)$$

A symmetric, balanced laminate with ply-percentage mix $(f_0, f_{\pm 45}, f_{90})$ is represented by its thickness-averaged (**smeared**) stiffness matrix:
$$[\bar{Q}_{\text{smear}}] = f_0 [\bar{Q}(0^\circ)] + \frac{f_{\pm 45}}{2}\big([\bar{Q}(45^\circ)] + [\bar{Q}(-45^\circ)]\big) + f_{90}[\bar{Q}(90^\circ)]$$
Effective engineering moduli come from inverting $[\bar{Q}_{\text{smear}}]$ ($E_x = 1/a_{11}$, $E_y = 1/a_{22}$, $G_{xy} = 1/a_{66}$), and the simply supported orthotropic skin-buckling constant is $K = \frac{2\pi^2}{12}\big(\sqrt{\bar{Q}_{11}\bar{Q}_{22}} + \bar{Q}_{12} + 2\bar{Q}_{66}\big)$. For the baseline `50/40/10` mix, the model gives $E_x = 92.40\text{ GPa}$, $E_y = 36.75\text{ GPa}$, and $G_{xy} = 19.08\text{ GPa}$ (and $E_x = 105.81\text{ GPa}$ for `60/30/10`), with $\bar{Q}_{11}(0^\circ) = 159.40\text{ GPa}$; for an isotropic plate, $N_{\text{cr}}$ reduces to $k_c = 4.000$.

## B.2 Cover-Panel Sizing and the Three Structural Checks (`sizing.py`)
At each spanwise station, the ultimate bending moment $M(y)$ produces an axial running load $N_x(y) = M(y) / [w(y)\,h(y)]$ on the upper and lower covers (reaching $8.458\text{ MN/m}$ at the root for an assumed $5\text{ t}$ reference wing and falling to zero at the free tip). For a given number of T-section stringers $N$ per cover ($h_w = 50\text{ mm}$, $b_f = 35\text{ mm}$), `size_covers` scans discrete stringer ply counts $n_{\text{st}} \in [n_{\min,\text{st}}, 90]$ ($A_{\text{st}} = n_{\text{st}} t_{\text{ply}}(h_w + b_f)$, smeared thickness $a = N A_{\text{st}} / w$) and selects the lightest $(n_s, n_{\text{st}})$ pair satisfying three checks:

1. **Axial strain limit ($\varepsilon \le 3500\text{ }\mu\varepsilon$):**
   $$t_{\text{req}} = \frac{N_x}{\varepsilon_{\text{allow}} E_x}, \qquad t_{s0} = \max\!\big(n_{\min} t_{\text{ply}},\; t_{\text{req}} - a\big)$$
2. **Local skin buckling between stringers (bay width $p = w / (N + 1)$):**
   $$\sigma_0 = \frac{N_x}{t_{s0} + a}, \qquad t_{\text{buck}} = p\sqrt{\frac{\sigma_0}{K}}, \qquad n_s = \left\lceil\frac{\max(t_{s0}, t_{\text{buck}})}{t_{\text{ply}}}\right\rceil$$
3. **Stringer Euler column buckling over one rib pitch ($L = 0.75\text{ m}$, pinned-pinned):**
   $$\sigma = \frac{N_x}{t_s + a}, \qquad P_{\text{cr}} = \frac{\pi^2 E_x (I_{\text{unit}}\, t_{\text{st}})}{L^2}, \qquad \sigma A_{\text{st}} \le P_{\text{cr}}$$

where $I_{\text{unit}}$ is the unit-thickness second moment of area of the T-section about its centroid. For $N = 8$ at $41.0\%$ semi-span ($y = 8.205\text{ m}$, $N_x = 4.036\text{ MN/m}$), the code sizes $n_s = 53$ skin plies and $n_{\text{st}} = 49$ stringer plies ($t_s + a = 12.4790\text{ mm}$), matching the hand strain-thickness check $t_{\text{req}} = 12.4784\text{ mm}$ to $0.0046\%$. Across $N = 6, 9, 14$, root skin thickness exceeds $100$ plies ($129, 124, 105$ plies) while the $8$-ply minimum gauge governs only the outermost $\sim 1.5\text{ m}$ near the tip.

## B.3 Stated Simplifications
- **Smeared laminate:** Bending stiffness $[D] = t^3 [\bar{Q}_{\text{smear}}]/12$ ignores ply stacking sequence; outer $\pm 45^\circ$ plies vs inner $0^\circ$ plies are not distinguished.
- **No flange crippling check:** Local buckling of the T-stringer web and flange is omitted (`size_covers` checks global Euler column buckling only).
- **Fixed stringer cross-section and uniform ply mix:** $h_w = 50\text{ mm}$ and $b_f = 35\text{ mm}$ are placeholders held constant across all wings, and skin and stringers share the same `50/40/10` ply mix with discrete $0.181\text{ mm}$ ply increments.
- **Pure axial bending cover load:** Transverse shear, torsion, and combined-load interaction on the covers are omitted.
