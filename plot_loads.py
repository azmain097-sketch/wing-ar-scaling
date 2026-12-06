import os
import matplotlib.pyplot as plt
from geometry import wing_geometry
from loads import ultimate_loads

# Reference wing (AR = 10, S = 160 m^2, TR = 0.6) and assumed 11.7 t wing mass (12% of MTOW)
g = wing_geometry()
m_wing = 11700.0  # [kg] both wings

# Compute ultimate shear V [N] and bending moment M [N m] envelopes
V, M = ultimate_loads(g, m_wing)
print(f"Root ultimate shear V[0]  = {V[0] / 1e6:.3f} MN")
print(f"Root ultimate moment M[0] = {M[0] / 1e6:.3f} MN m")

# Plot V(y) and M(y) side by side in MN and MN m
os.makedirs("figures", exist_ok=True)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(g["y"], V / 1e6)
ax1.set_xlabel("Spanwise position y [m]")
ax1.set_ylabel("Ultimate shear force V [MN]")
ax1.set_title("Ultimate Shear Envelope (AR = 10)")

ax2.plot(g["y"], M / 1e6)
ax2.set_xlabel("Spanwise position y [m]")
ax2.set_ylabel("Ultimate bending moment M [MN m]")
ax2.set_title("Ultimate Bending Moment Envelope (AR = 10)")

plt.tight_layout()
plt.savefig("figures/loads.png", dpi=200)
plt.show()
