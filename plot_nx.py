import os
import matplotlib.pyplot as plt
from geometry import wing_geometry
from loads import ultimate_loads

# Reference wing (AR = 10, S = 160 m^2, TR = 0.6) with assumed 5 t wing structural mass
g = wing_geometry()
_, M = ultimate_loads(g, m_wing=5000.0)

# Cover running load N_x [N/m] = M / (w * h): each skin (top/bottom) carries bending moment M as force couple F*h
Nx = M / (g["w"] * g["h"])

print(f"Root running load N_x[0] = {Nx[0] / 1e6:.3f} MN/m")
print(f"Tip  running load N_x[-1] = {Nx[-1]:.3f} N/m")

os.makedirs("figures", exist_ok=True)
plt.plot(g["y"], Nx / 1e6)
plt.xlabel("Spanwise position y [m]")
plt.ylabel("Cover running load N_x [MN/m]")
plt.title("Ultimate Cover Running Load (AR = 10, m_wing = 5 t)")
plt.savefig("figures/nx_cover.png", dpi=200)
plt.show()
