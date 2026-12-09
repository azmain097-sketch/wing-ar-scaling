import os
import pandas as pd
import sizing as sz

rows = []
for AR in range(8, 15):
    r = sz.size_wing(AR, 0.6, 0.12)
    rows.append(
        dict(
            AR=AR,
            mass_kg=round(r["mass"], 2),
            mass_t=round(r["mass"] / 1000.0, 4),
            N_star=r["N_star"],
            f_min=round(r["f_min"], 4),
            converged=r["converged"],
            iterations=r["iterations"],
        )
    )

df = pd.DataFrame(rows)
os.makedirs("tables", exist_ok=True)
df.to_csv("tables/ar_sweep_day37.csv", index=False)
print(df.to_string(index=False))
print("\nMass strictly increasing with AR:", bool(df["mass_kg"].is_monotonic_increasing))
