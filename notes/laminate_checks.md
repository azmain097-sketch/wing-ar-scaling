# Laminate & Buckling Checks (Day 23)

## Smeared IM7/8552 Laminate Properties
- 0° ply $\bar{Q}_{11}$ = `159.40 GPa` (expected `~159.4 GPa`).

| Ply mix ($0^\circ / \pm 45^\circ / 90^\circ$) | $E_x$ [GPa] | $E_y$ [GPa] | $G_{xy}$ [GPa] | Notes |
| --- | --- | --- | --- | --- |
| `50/40/10` (baseline) | `92.40` | `36.75` | `19.08` | Matches roadmap check (`92.4, 36.8, 19.1 GPa`) |
| `60/30/10` (stiffer in spanwise $x$) | `105.81` | `34.13` | `15.48` | Matches roadmap check (`Ex ~ 105.8 GPa`) |

## Isotropic Plate Buckling Check
- Reference isotropic plate ($E = 70\text{ GPa}$, $\nu = 0.3$, $t = 2\text{ mm}$, $p = 0.2\text{ m}$):
- Buckling coefficient $k_c = \dfrac{N_{\text{cr}}}{\pi^2 D / p^2} = \mathbf{4.000000000}$ (verified by `test_isotropic_buckling_coefficient_is_4`).
