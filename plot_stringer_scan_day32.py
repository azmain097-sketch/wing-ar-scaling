import os
import numpy as np
import matplotlib.pyplot as plt
import sizing as sz

N_vals = list(range(6, 21))
masses = [sz.size_wing(10, 0.6, 0.12, N_range=(N,))["mass"] for N in N_vals]

m_arr = np.array(masses)
idx_min = int(np.argmin(m_arr))
N_star = N_vals[idx_min]
m_min = m_arr[idx_min]
spread_pct = (m_arr.max() - m_min) / m_min * 100

for N, m in zip(N_vals, masses):
    diff_pct = (m - m_min) / m_min * 100
    print(f"N={N:2d}: mass = {m:7.2f} kg ({m/1000:.4f} t)  [+{diff_pct:.2f}% vs min]")
print(f"\nBest N = {N_star} ({m_min:.2f} kg); total spread over N=6..20 is {spread_pct:.2f}%")

os.makedirs("figures", exist_ok=True)
plt.plot(N_vals, m_arr / 1000.0, marker="o")
plt.plot(N_star, m_min / 1000.0, marker="s", markersize=9, label=f"Optimum N* = {N_star}")
plt.xticks(N_vals)
plt.xlabel("Number of stringers per cover, N")
plt.ylabel("Uncalibrated wing-box mass [t]")
plt.title("Stringer Count Scan (AR = 10, TR = 0.6, t/c = 0.12)")
plt.legend()
plt.tight_layout()
plt.savefig("figures/stringer_scan_AR10.png", dpi=200)
plt.show()
