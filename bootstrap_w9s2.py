import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from fit_equations import fit_power_law

df = pd.read_csv("tables/results_nmin8.csv").query("ok == True")
train, _ = train_test_split(df, test_size=0.2, random_state=42)

rng = np.random.default_rng(42)
B = 2000
rows = []

for target in ("mass", "N_star", "f_min"):
    d = train[train[target] > 0].reset_index(drop=True)
    pt = fit_power_law(d, target)
    boots = np.empty((B, 4))
    n = len(d)
    for b in range(B):
        idx = rng.integers(0, n, size=n)
        boots[b] = fit_power_law(d.iloc[idx], target)

    lo = np.percentile(boots, 2.5, axis=0)
    hi = np.percentile(boots, 97.5, axis=0)
    for i, param in enumerate(["ln_C", "a_AR", "b_TR", "c_tc"]):
        rows.append(
            dict(
                target=target,
                param=param,
                estimate=round(float(pt[i]), 4),
                ci95_low=round(float(lo[i]), 4),
                ci95_high=round(float(hi[i]), 4),
            )
        )

out = pd.DataFrame(rows)
out.to_csv("tables/bootstrap_exponents_w9s2.csv", index=False)
print(out.to_string(index=False))
