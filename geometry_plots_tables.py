import os
import pandas as pd
import matplotlib.pyplot as plt
from geometry import wing_geometry

# Compute reference wing geometry (AR = 10, S = 160 m^2, TR = 0.6)
g = wing_geometry()

# Ensure output folders exist before saving
os.makedirs("figures", exist_ok=True)
os.makedirs("tables", exist_ok=True)

# 1. Plot chord, box width, and box height along the semi-span
plt.plot(g["y"], g["c"], label="Chord c")
plt.plot(g["y"], g["w"], label="Box width w")
plt.plot(g["y"], g["h"], label="Box height h")
plt.xlabel("Spanwise position y [m]")
plt.ylabel("Dimension [m]")
plt.title("Wing & Wing-Box Geometry (AR = 10)")
plt.legend()
plt.savefig("figures/geometry.png", dpi=200)
plt.show()

# 2. Save the 40 stations as a CSV table and read it back to verify
df = pd.DataFrame({"y": g["y"], "c": g["c"], "w": g["w"], "h": g["h"]})
df.to_csv("tables/geometry_AR10.csv", index=False)
print(pd.read_csv("tables/geometry_AR10.csv").head())