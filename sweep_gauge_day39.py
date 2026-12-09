import os
import pandas as pd
import sizing as sz

KAPPA = 2.6
rows = []
for AR in range(8, 15):
    row = {"AR": AR}
    for n_min in (4, 8, 12):
        r = sz.size_wing(AR, 0.6, 0.12, n_min=n_min, n_stations=100, kappa=KAPPA)
        row[f"fmin_{n_min}ply"] = round(r["f_min"], 4)
        row[f"Nstar_{n_min}ply"] = r["N_star"]
        row[f"mass_{n_min}ply_t"] = round(r["mass"] / 1000.0, 3)
    rows.append(row)

df = pd.DataFrame(rows)
os.makedirs("tables", exist_ok=True)
df.to_csv("tables/fmin_by_ar_gauge_day39.csv", index=False)

cols = ["AR", "fmin_4ply", "fmin_8ply", "fmin_12ply", "Nstar_4ply", "Nstar_8ply", "Nstar_12ply"]
print(df[cols].to_string(index=False))
