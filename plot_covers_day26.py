import os
import numpy as np
import matplotlib.pyplot as plt
from geometry import wing_geometry
import loads as ld
import materials as mat
import sizing as sz

# Reference wing (AR = 10, S = 160 m^2, TR = 0.6) with 5 t wing mass for loads
g = wing_geometry()
_, M = ld.ultimate_loads(g, m_wing=5000.0)
Nx = M / (g["w"] * g["h"])

par = sz.DEFAULTS
pr = mat.laminate_props(par["f"])

os.makedirs("figures", exist_ok=True)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

for N in (6, 9, 14):
    n_s, n_st = sz.size_covers(Nx, g["w"], N, par, pr)
    min_mask = n_s <= par["n_min"]
    y_min_start = g["y"][min_mask][0] if np.any(min_mask) else np.nan
    print(f"N={N:2d}: root skin={int(n_s[0])} plies, root stringer={int(n_st[0])} plies, "
          f"min-gauge (8 plies) starts at y={y_min_start:.2f} m ({int(min_mask.sum())}/40 stations)")
    ax1.plot(g["y"], n_s, label=f"N = {N}")
    ax2.plot(g["y"], n_st, label=f"N = {N}")

ax1.axhline(par["n_min"], color="k", linestyle="--", linewidth=1, label="Min gauge (8)")
ax1.set_xlabel("Spanwise position y [m]")
ax1.set_ylabel("Skin plies n_s")
ax1.set_title("Skin Ply Count Along Semi-Span")
ax1.legend()

ax2.axhline(par["n_min_st"], color="k", linestyle="--", linewidth=1, label="Min gauge (8)")
ax2.set_xlabel("Spanwise position y [m]")
ax2.set_ylabel("Stringer plies n_st")
ax2.set_title("Stringer Ply Count Along Semi-Span")
ax2.legend()

plt.tight_layout()
plt.savefig("figures/covers_plies.png", dpi=200)
plt.show()
