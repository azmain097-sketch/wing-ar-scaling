import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("tables/results_nmin8.csv").query("ok == True").reset_index(drop=True)
df["design_id"] = df.index

# 1. 80/20 random hold-out split (matches fit_equations.py: random_state=42)
train_idx, test_idx = train_test_split(df.index, test_size=0.2, random_state=42)
df["holdout_split"] = "train"
df.loc[test_idx, "holdout_split"] = "test"

# 2. Extrapolation split (train AR <= 12, test AR > 12)
df["extrap_split"] = df["AR"].apply(lambda ar: "train" if ar <= 12.0 else "test")

out_cols = ["design_id", "AR", "TR", "tc", "mass", "N_star", "f_min", "holdout_split", "extrap_split"]
df[out_cols].to_csv("tables/splits_nmin8.csv", index=False)

for col in ("holdout_split", "extrap_split"):
    print(f"=== {col} ===")
    for grp, sub in df.groupby(col):
        print(
            f"  {grp:5s}: n={len(sub):3d} ({len(sub)/len(df)*100:4.1f}%), "
            f"AR=[{sub.AR.min():.2f}, {sub.AR.max():.2f}], "
            f"TR=[{sub.TR.min():.2f}, {sub.TR.max():.2f}], "
            f"tc=[{sub.tc.min():.3f}, {sub.tc.max():.3f}]"
        )
