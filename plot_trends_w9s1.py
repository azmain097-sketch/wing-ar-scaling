import os
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("tables/results_nmin8.csv").query("ok == True")

targets = [
    ("mass", "Wing-box mass [kg]", "Mass vs AR"),
    ("N_star", "Optimal stringer count N*", "N* vs AR"),
    ("f_min", "Min-gauge area share f_min", "f_min vs AR"),
]

os.makedirs("figures", exist_ok=True)
fig, axes = plt.subplots(2, 3, figsize=(13, 7.5))

for col_idx, (col, ylabel, title) in enumerate(targets):
    # Top row: linear axes
    ax_lin = axes[0, col_idx]
    sc1 = ax_lin.scatter(df["AR"], df[col], c=df["tc"], cmap="viridis", s=18, alpha=0.8)
    ax_lin.set_xlabel("Aspect ratio AR")
    ax_lin.set_ylabel(ylabel)
    ax_lin.set_title(f"{title} (linear)")

    # Bottom row: log-log axes
    ax_log = axes[1, col_idx]
    sc2 = ax_log.scatter(df["AR"], df[col], c=df["tc"], cmap="viridis", s=18, alpha=0.8)
    ax_log.set_xscale("log")
    ax_log.set_yscale("log")
    ax_log.set_xlabel("Aspect ratio AR (log scale)")
    ax_log.set_ylabel(f"{ylabel} (log scale)")
    ax_log.set_title(f"{title} (log-log)")

cbar = fig.colorbar(sc2, ax=axes.ravel().tolist(), shrink=0.8, pad=0.02)
cbar.set_label("Thickness ratio t/c")
fig.suptitle("Outputs vs Aspect Ratio (n_min = 8, N = 250)")
plt.savefig("figures/trends_linear_loglog.png", dpi=200, bbox_inches="tight")
plt.show()
