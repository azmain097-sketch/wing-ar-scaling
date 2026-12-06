import numpy as np
from geometry import wing_geometry
import loads as ld
import materials as mat
import starter.sizing as sz

# Reference wing (AR = 10, S = 160 m^2, TR = 0.6) with 5 t wing mass for loads
g = wing_geometry()
_, M = ld.ultimate_loads(g, m_wing=5000.0)
Nx = M / (g["w"] * g["h"])

par = sz.DEFAULTS
pr = mat.laminate_props(par["f"])
N = 8  # reference stringer count per cover
n_s, n_st = sz.size_covers(Nx, g["w"], N, par, pr)

# Pick station closest to 40% of the semi-span (s = 20 m -> y ~ 8 m)
idx = int(np.argmin(np.abs(g["y"] - 0.4 * g["s"])))
y_st = g["y"][idx]
w_st = g["w"][idx]
Nx_st = Nx[idx]

# Starter plies -> physical thicknesses [m]
t_s = n_s[idx] * mat.T_PLY
A_st = n_st[idx] * mat.T_PLY * (par["hw"] + par["bf"])
a = N * A_st / w_st
t_code = t_s + a

# Hand check formula: strength-required smeared cover thickness t_req = Nx / (eps_allow * Ex)
t_hand = Nx_st / (mat.EPS_ALLOW * pr["Ex"])
rel_diff_pct = abs(t_code - t_hand) / t_hand * 100

print(f"Station idx = {idx}: y = {y_st:.3f} m ({y_st / g['s'] * 100:.1f}% semi-span)")
print(f"w = {w_st:.4f} m, Nx = {Nx_st:,.1f} N/m, Ex = {pr['Ex']/1e9:.4f} GPa")
print(f"Starter plies: skin n_s = {int(n_s[idx])} (t_s = {t_s*1e3:.4f} mm), "
      f"stringer n_st = {int(n_st[idx])} (a = {a*1e3:.4f} mm)")
print(f"Code smeared cover thickness (t_s + a) = {t_code*1e3:.4f} mm")
print(f"Hand strength thickness Nx/(eps*Ex)    = {t_hand*1e3:.4f} mm ({t_hand/mat.T_PLY:.2f} plies)")
print(f"Difference = {rel_diff_pct:.4f}% (target < 1%)")
