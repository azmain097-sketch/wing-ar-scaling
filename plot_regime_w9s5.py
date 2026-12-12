import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from fit_equations import fit_power_law

df4 = pd.read_csv("tables/results_nmin4.csv").query("ok == True")
df8 = pd.read_csv("tables/results_nmin8.csv").query("ok == True")
df12 = pd.read_csv("tables/results_nmin12.csv").query("ok == True")
df_ref = pd.read_csv("tables/fmin_by_ar_gauge_day39.csv")

os.makedirs("figures", exist_ok=True)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)

datasets = [
    (4, df4, "fmin_4ply", "#1b9e77", "4 plies (0.72 mm)"),
    (8, df8, "fmin_8ply", "#d95f02", "8 plies (1.45 mm, baseline)"),
    (12, df12, "fmin_12ply", "#7570b3", "12 plies (2.17 mm)"),
]

ar_grid = np.linspace(8.0, 14.0, 100)
for n_min, d, ref_col, color, label in datasets:
    # Left panel: LHS cloud + median-TR/tc power-law trendline
    ax1.scatter(d["AR"], 100 * d["f_min"], color=color, s=14, alpha=0.35)
    coef = fit_power_law(d[d["f_min"] > 0], "f_min")
    y_line = np.exp(coef[0]) * ar_grid**coef[1] * (0.45**coef[2]) * (0.12**coef[3])
    ax1.plot(ar_grid, 100 * y_line, color=color, linewidth=2.2, label=label)

    # Right panel: reference wing (TR=0.6, tc=0.12, n_stations=100)
    ax2.plot(df_ref["AR"], 100 * df_ref[ref_col], color=color, marker="o", linewidth=2, label=label)

    below5 = 100 * (d["f_min"] < 0.05).mean()
    print(f"n_min={n_min:2d}: n={len(d):3d}, f_min={100*d.f_min.min():.2f}%–{100*d.f_min.max():.2f}% "
          f"(median {100*d.f_min.median():.2f}%), share <5%={below5:.1f}%, a_AR={coef[1]:.3f}")

for ax, title in [
    (ax1, "All LHS Designs (Trend at TR=0.45, t/c=0.12)"),
    (ax2, "Reference Wing (TR=0.60, t/c=0.12)"),
]:
    ax.axhline(5.0, color="black", linestyle="--", linewidth=1.1, label="5% operational threshold")
    ax.axvline(12.0, color="gray", linestyle=":", linewidth=1.1, label="AR = 12 extrap. boundary")
    ax.set_xlabel("Aspect ratio AR")
    ax.set_title(title)
    ax.set_ylim(0, 10)
    ax.grid(alpha=0.25)

ax1.set_ylabel("Minimum-gauge skin share f_min [%]")
ax1.legend(fontsize=8, loc="upper right")
ax2.legend(fontsize=8, loc="upper right")
fig.suptitle("Minimum-Gauge Sensitivity & Regime Boundary (n_stations = 100, kappa = 2.6)")
plt.tight_layout()
plt.savefig("figures/regime_fmin.png", dpi=200)
plt.show()
