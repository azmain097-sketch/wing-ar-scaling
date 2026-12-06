# Method A: Wing Geometry and Aerodynamic–Inertial Loads

## A.1 Planform and Wing-Box Geometry (`geometry.py`)
For a specified wing planform area $S$ ($160\text{ m}^2$ fixed), aspect ratio $AR$ ($8\text{–}14$), taper ratio $TR$ ($0.3\text{–}0.6$), and thickness-to-chord ratio $t/c$ ($0.10\text{–}0.14$), the total wingspan $b$, semi-span $s$, root chord $c_r$, and tip chord $c_t$ are computed assuming an untwisted trapezoidal planform:

$$b = \sqrt{AR \cdot S}, \qquad s = \frac{b}{2}, \qquad c_r = \frac{2S}{b(1 + TR)}, \qquad c_t = TR \cdot c_r$$

The semi-span is discretised into $n = 40$ evenly spaced spanwise stations $y \in [0, s]$ from root to tip. At each station, the local chord $c(y)$, structural wing-box width $w(y)$, and effective structural box height $h(y)$ are:

$$c(y) = c_r \left[1 - (1 - TR)\frac{y}{s}\right], \qquad w(y) = (x_{\text{rs}} - x_{\text{fs}})\,c(y), \qquad h(y) = k_h\,(t/c)\,c(y)$$

Following the base-paper reference layout (Ziakos & Cini, 2026), the front and rear spars are placed at $x_{\text{fs}} = 0.15$ and $x_{\text{rs}} = 0.65$ of local chord ($w = 0.50\,c$). Box depth uses the stated geometric assumption $k_h = 0.9$, representing the average structural depth between spars inside the aerofoil contour.

## A.2 Spanwise Lift, Weight Relief, Shear, and Bending Moment (`loads.py`)
Spanwise aerodynamic lift per unit span $l(y)$ is approximated using Schrenk's method (Schrenk, 1940) as the equal-weight average of a chord-proportional distribution and an ideal elliptic distribution:

$$l(y) = \frac{1}{2}\left[\frac{n W c(y)}{S} + \frac{4 n W}{\pi b}\sqrt{1 - \left(\frac{y}{s}\right)^2}\right]$$

where $W = (W/S)\,S$ is the aircraft weight ($W/S = 6000\text{ N/m}^2$ fixed in the structural data set) and $n$ is the load factor. Net distributed load per unit span $q(y)$ subtracts inertial relief from wing-box structural mass $m_{\text{wing}}$ (distributed proportional to $c$), trailing-edge/high-lift mass (`te_frac = 0.03` of MTOW, placeholder), and wing-box fuel (`fuel_frac = 0.20` of MTOW carried out to $0.70\,s$, distributed proportional to $c^2$):

$$q(y) = n\left[l_{1g}(y) - w_{\text{struct}}(y) - w_{\text{te}}(y) - w_{\text{fuel}}(y)\right]$$

Concentrated engine point loads (`turboprop_mass = 1500 kg` at $0.30\,s$ and five outboard motors of `200 kg` each across $0.45\text{–}0.95\,s$, placeholders) are included as downward step forces. Shear force $V(y)$ and bending moment $M(y)$ are integrated inward from the free wingtip ($V(s) = M(s) = 0$) by trapezoidal quadrature:

$$V(y) = \int_y^s q(\eta)\,d\eta + \sum_{y_p \ge y} P_p, \qquad M(y) = \int_y^s V(\eta)\,d\eta$$

The sizing envelope takes the station-wise maximum absolute values across the $+2.5g$ and $-1.0g$ limit cases scaled by the $1.5$ ultimate safety factor ($+3.75g$ and $-1.5g$). For the $AR = 10$ reference wing at $m_{\text{wing}} = 11.7\text{ t}$, the root ultimate shear is $1.077\text{ MN}$ and the root ultimate bending moment is $10.288\text{ MN}\cdot\text{m}$.

## A.3 Key Assumptions and Mini-Sensitivity Check
All geometric and load placeholders are logged in `notes/assumptions.md` (`k_h = 0.9`, fixed $W/S = 6000\text{ N/m}^2$, fuel/trailing-edge fractions, and engine masses/positions). Reducing `fuel_frac` from $0.20$ to $0.10$ at $m_{\text{wing}} = 11.7\text{ t}$ decreases inertial bending relief inside the wing box and raises the root ultimate bending moment from $10.2885\text{ MN}\cdot\text{m}$ to $11.4206\text{ MN}\cdot\text{m}$ (**$+11.00\%$**), showing why fuel-relief assumptions must be checked in the Week 7 robustness study.

## A.4 Verification Tests Passed
Five automated `pytest` unit tests verify Geometry and Loads against closed-form answers:
1. Reference span and chords (`b = 40.0 m`, `c_root = 5.0 m`, `c_tip = 3.0 m`, tolerance `< 1e-9`).
2. Integrated planform area equals $S = 160\text{ m}^2$ (relative error `< 1e-3`).
3. Integrated Schrenk lift over both semi-wings matches $W$ within `0.5%` (observed `0.077%` error at `n = 40`).
4. Uniform cantilever beam (`s = 20 m`, `q = 1000 N/m`) matches exact root shear ($20{,}000\text{ N}$) and root moment ($200{,}000\text{ N}\cdot\text{m}$).
5. Elliptic lift root bending moment matches $4 L_{\text{semi}} s / (3\pi)$ within `1%` (ratio `0.9967` at `n = 40`, `0.9999` at `n = 400`).
