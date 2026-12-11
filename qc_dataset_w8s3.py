import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("figures", exist_ok=True)

files = [
    "tables/results_nmin8.csv",
    "tables/results_nmin4.csv",
    "tables/results_nmin12.csv",
]
for path in files:
    d = pd.read_csv(path)
    num_cols = ["AR", "TR", "tc", "mass", "N_star", "f_min"]
    nans = int(d[num_cols].isna().sum().sum())
    print(f"{path}: rows={len(d)}, ok={int(d.ok.sum())}, converged={int(d.converged.sum())}, "
          f"NaNs={nans}, duplicates={int(d.duplicated(['AR', 'TR', 'tc']).sum())}")

df = pd.read_csv("tables/results_nmin8.csv").query("ok == True").copy()
cols = ["AR", "TR", "tc", "mass", "N_star", "f_min"]

# 1. Histograms
fig, axes = plt.subplots(2, 3, figsize=(11, 6))
labels = {
    "AR": "Aspect ratio AR",
    "TR": "Taper ratio TR",
    "tc": "Thickness ratio t/c",
    "mass": "Wing-box mass [kg]",
    "N_star": "Optimal stringers N*",
    "f_min": "Min-gauge share f_min",
}
for ax, col in zip(axes.ravel(), cols):
    bins = range(6, 19) if col == "N_star" else 20
    ax.hist(df[col], bins=bins, edgecolor="black", alpha=0.8)
    ax.set_xlabel(labels[col])
    ax.set_ylabel("Count")
fig.suptitle("Quality Control Histograms (n_min = 8, N = 250)")
plt.tight_layout()
plt.savefig("figures/qc_histograms.png", dpi=200)
plt.close(fig)

# 2. Pair plot (scatter matrix)
axes_mat = pd.plotting.scatter_matrix(
    df[cols], figsize=(10, 10), diagonal="hist", alpha=0.6, s=16
)
for ax in axes_mat.ravel():
    ax.tick_params(labelsize=7)
plt.suptitle("Quality Control Pair Plot (n_min = 8, N = 250)", y=1.0)
plt.tight_layout()
plt.savefig("figures/qc_pairplot.png", dpi=200)
plt.close()

# 3. IQR outlier check for mass, N_star, f_min
print("\n=== IQR Outlier & Extreme-Design Inspection (n_min = 8) ===")
for col in ["mass", "N_star", "f_min"]:
    q1, q3 = df[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    out = df[(df[col] < lo) | (df[col] > hi)]
    print(f"{col}: Q1={q1:.4f}, Q3={q3:.4f}, IQR fences=[{lo:.4f}, {hi:.4f}], outliers={len(out)}")
    if len(out) > 0:
        print(out[cols].round(4).to_string(index=False))

print("\nLightest & heaviest designs:")
print(df.nsmallest(2, "mass")[cols].round(4).to_string(index=False))
print(df.nlargest(2, "mass")[cols].round(4).to_string(index=False))
