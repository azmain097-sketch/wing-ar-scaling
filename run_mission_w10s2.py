import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import mission as ms

# Midpoint of justified PARAMS ranges (Raymer 2018)
CD0, e, cT = 0.021, 0.83, 1.55e-4
AR_grid = np.linspace(8.0, 14.0, 61)

rows = []
for AR in AR_grid:
    fuel, mtow = ms.fuel_burn(AR, CD0, e, cT, ms.explicit_mass_law)
    m_wing = ms.explicit_mass_law(AR, mtow)
    CL = 0.97 * mtow * ms.G / (0.5 * ms.PARAMS["rho"] * ms.PARAMS["V"]**2 * ms.PARAMS["S"])
    LD = ms.lift_to_drag(CL, AR, CD0, e)
    b = np.sqrt(AR * ms.PARAMS["S"])
    rows.append(dict(AR=round(float(AR), 2), span_m=round(float(b), 2),
                     fuel_kg=round(float(fuel), 1), mtow_kg=round(float(mtow), 1),
                     m_wing_kg=round(float(m_wing), 1), LD=round(float(LD), 2)))

df = pd.DataFrame(rows)
os.makedirs("tables", exist_ok=True)
os.makedirs("figures", exist_ok=True)
df.to_csv("tables/fuel_vs_ar_w10s2.csv", index=False)

print(df[df["AR"].isin([8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0])].to_string(index=False))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))
ax1.plot(df["AR"], df["fuel_kg"] / 1000.0, color="#1f77b4", linewidth=2.2)
ax1.axvline(8.1, color="crimson", linestyle="--", linewidth=1.2, label="Code C limit (b=36 m)")
ax1.set_xlabel("Aspect ratio AR")
ax1.set_ylabel("Mission fuel burn [t]")
ax1.set_title("Fuel Burn vs Aspect Ratio (S = 160 m^2)")
ax1.grid(alpha=0.25)
ax1.legend(fontsize=8)

ax2.plot(df["AR"], df["mtow_kg"] / 1000.0, label="MTOW [t]", linewidth=2.0)
ax2.plot(df["AR"], df["m_wing_kg"] / 1000.0, label="Wing-box mass [t]", linewidth=2.0)
ax2.set_xlabel("Aspect ratio AR")
ax2.set_ylabel("Mass [t]")
ax2.set_title("MTOW & Wing-Box Mass Closure (Option B)")
ax2.grid(alpha=0.25)
ax2.legend(fontsize=8)

plt.tight_layout()
plt.savefig("figures/fuel_vs_ar.png", dpi=200)
plt.show()
