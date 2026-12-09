import os
import numpy as np
import pandas as pd
from scipy.stats import qmc
import sizing as sz

KAPPA = 2.6

# 30 Latin Hypercube designs across (AR, TR, tc)
u = qmc.LatinHypercube(d=3, seed=42).random(n=30)
X = qmc.scale(u, l_bounds=[8.0, 0.3, 0.10], u_bounds=[14.0, 0.6, 0.14])

cases = [
    ("Baseline (k_h=0.9, 0%, fuel=0.20)", dict(k_h=0.9, hw=0.050, bf=0.035, loads={"fuel_frac": 0.20})),
    ("Box height k_h = 0.8",              dict(k_h=0.8, hw=0.050, bf=0.035, loads={"fuel_frac": 0.20})),
    ("Box height k_h = 1.0",              dict(k_h=1.0, hw=0.050, bf=0.035, loads={"fuel_frac": 0.20})),
    ("Stringer size -20% (40x28 mm)",     dict(k_h=0.9, hw=0.040, bf=0.028, loads={"fuel_frac": 0.20})),
    ("Stringer size -10% (45x31.5 mm)",   dict(k_h=0.9, hw=0.045, bf=0.0315, loads={"fuel_frac": 0.20})),
    ("Stringer size +20% (60x42 mm)",     dict(k_h=0.9, hw=0.060, bf=0.042, loads={"fuel_frac": 0.20})),
    ("Fuel fraction = 0.10",              dict(k_h=0.9, hw=0.050, bf=0.035, loads={"fuel_frac": 0.10})),
    ("Fuel fraction = 0.30",              dict(k_h=0.9, hw=0.050, bf=0.035, loads={"fuel_frac": 0.30})),
]

rows = []
for name, kw in cases:
    valid_X, masses = [], []
    for AR, TR, tc in X:
        try:
            r = sz.size_wing(AR, TR, tc, kappa=KAPPA, **kw)
            valid_X.append([AR, TR, tc])
            masses.append(r["mass"])
        except ValueError:
            pass

    if len(masses) < 5:
        rows.append(
            dict(case=name, n_ok=len(masses), a_AR=np.nan, b_TR=np.nan, c_tc=np.nan, R2_log=np.nan, mean_mass_t=np.nan)
        )
        continue

    valid_X = np.array(valid_X)
    y_log = np.log(np.array(masses))
    A = np.column_stack([np.ones(len(valid_X)), np.log(valid_X)])
    beta, *_ = np.linalg.lstsq(A, y_log, rcond=None)
    pred = A @ beta
    r2 = 1.0 - np.sum((y_log - pred) ** 2) / np.sum((y_log - y_log.mean()) ** 2)
    rows.append(
        dict(
            case=name,
            n_ok=len(masses),
            a_AR=round(float(beta[1]), 4),
            b_TR=round(float(beta[2]), 4),
            c_tc=round(float(beta[3]), 4),
            R2_log=round(float(r2), 4),
            mean_mass_t=round(float(np.mean(masses) / 1000.0), 3),
        )
    )

df = pd.DataFrame(rows)
base_a = df.loc[0, "a_AR"]
df["delta_a"] = (df["a_AR"] - base_a).round(4)

os.makedirs("tables", exist_ok=True)
df.to_csv("tables/robustness_w7s3.csv", index=False)
print(df.to_string(index=False))
