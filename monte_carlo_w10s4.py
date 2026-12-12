import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from fit_equations import fit_power_law, predict_power_law
import mission as ms

# 1. Exact sigma_fit from 50-design hold-out relative residuals
df = pd.read_csv("tables/results_nmin8.csv").query("ok == True")
tr, te = train_test_split(df, test_size=0.2, random_state=42)
coef = fit_power_law(tr, "mass")
rel_res = (te["mass"] - predict_power_law(coef, te)) / te["mass"]
sigma_fit = float(np.std(rel_res, ddof=1))

# 2. In-domain Monte Carlo (n=1500, seed=42, AR in [8, 14])
n = 1500
rng = np.random.default_rng(42)
AR_grid = np.linspace(8.0, 14.0, 61)
AR_ext = np.linspace(8.0, 30.0, 111)  # exploratory range beyond AR=14 fit domain

fuel_curves = np.empty((n, len(AR_grid)))
ar_opt_in = np.empty(n)
ar_opt_ext = np.empty(n)
save_vs_10 = np.empty(n)
save_vs_codec = np.empty(n)

for i in range(n):
    CD0, e, cT = (rng.uniform(*ms.PARAMS[k]) for k in ("CD0", "e", "cT"))
    eps = rng.normal(0.0, sigma_fit)
    fc = [ms.fuel_burn(ar, CD0, e, cT, ms.explicit_mass_law, eps)[0] for ar in AR_grid]
    fuel_curves[i] = fc
    ar_opt_in[i] = AR_grid[int(np.argmin(fc))]

    f10 = ms.fuel_burn(10.0, CD0, e, cT, ms.explicit_mass_law, eps)[0]
    f81 = ms.fuel_burn(8.1, CD0, e, cT, ms.explicit_mass_law, eps)[0]
    save_vs_10[i] = (f10 - fc[-1]) / f10 * 100.0
    save_vs_codec[i] = (f81 - fc[-1]) / f81 * 100.0

    fext = [ms.fuel_burn(ar, CD0, e, cT, ms.explicit_mass_law, eps)[0] for ar in AR_ext]
    ar_opt_ext[i] = AR_ext[int(np.argmin(fext))]

p05, p50, p95 = np.percentile(fuel_curves, [5, 50, 95], axis=0)

print(f"Hold-out residual sigma_fit = {sigma_fit:.5f} ({sigma_fit*100:.2f}%)")
print(f"In-domain AR_opt [8, 14]    : median={np.median(ar_opt_in):.2f}, 5-95%={np.percentile(ar_opt_in, [5, 95])}")
print(f"Fuel at AR=10 [kg]          : median={np.median(fuel_curves[:, 20]):.1f}, 5-95%={np.percentile(fuel_curves[:, 20], [5, 95]).round(1)}")
print(f"Fuel at AR=14 [kg]          : median={p50[-1]:.1f}, 5-95%=[{p05[-1]:.1f}, {p95[-1]:.1f}]")
print(f"Fuel saving AR=14 vs AR=10  : median={np.median(save_vs_10):.2f}%, 5-95%={np.percentile(save_vs_10, [5, 95]).round(2)}")
print(f"Fuel saving AR=14 vs Code C : median={np.median(save_vs_codec):.2f}%, 5-95%={np.percentile(save_vs_codec, [5, 95]).round(2)}")
print(f"Extrapolated AR_opt [8, 30] : median={np.median(ar_opt_ext):.2f}, 5-95%={np.percentile(ar_opt_ext, [5, 95]).round(2)}")

os.makedirs("figures", exist_ok=True)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.3))

ax1.fill_between(AR_grid, p05 / 1000.0, p95 / 1000.0, color="#1f77b4", alpha=0.22, label="5–95% band (n=1,500)")
ax1.plot(AR_grid, p50 / 1000.0, color="#1f77b4", linewidth=2.2, label="Median fuel burn")
ax1.axvline(8.1, color="crimson", linestyle="--", linewidth=1.2, label="Code C limit (AR = 8.1)")
ax1.set_xlabel("Aspect ratio AR")
ax1.set_ylabel("Mission fuel burn [t]")
ax1.set_title("Monte Carlo Fuel Burn vs AR (S = 160 m^2)")
ax1.grid(alpha=0.25)
ax1.legend(fontsize=8)

ax2.hist(save_vs_10, bins=25, color="#2ca02c", edgecolor="black", alpha=0.8)
ax2.axvline(np.median(save_vs_10), color="black", linestyle="--", linewidth=1.4,
            label=f"Median: {np.median(save_vs_10):.2f}%")
ax2.set_xlabel("Fuel saving at AR = 14 vs AR = 10 [%]")
ax2.set_ylabel("Monte Carlo count")
ax2.set_title("Fuel-Saving Uncertainty Band (AR 14 vs AR 10)")
ax2.grid(alpha=0.25)
ax2.legend(fontsize=8)

plt.tight_layout()
plt.savefig("figures/monte_carlo_mission.png", dpi=200)
plt.show()
