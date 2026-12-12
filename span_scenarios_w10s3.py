import os
import numpy as np
import pandas as pd
import mission as ms

CD0, e, cT = 0.021, 0.83, 1.55e-4
S = ms.PARAMS["S"]  # 160 m^2

scenarios = [
    ("Reference AR=10 baseline", 10.0, 10.0, "In-domain anchor"),
    ("ICAO Code C (b < 36 m)", 8.0, 36.0**2 / S, "Span cap AR_max = 8.10"),
    ("ICAO Code D (b < 52 m, in-domain)", 8.0, 14.0, "Unconstrained in AR 8-14 (b=47.3 m < 52 m)"),
    ("ICAO Code D (b = 52 m extrap.)", 8.0, min(16.9, 52.0**2 / S), "Extrapolated beyond AR=14 fit range"),
]

rows = []
for name, ar_lo, ar_hi, note in scenarios:
    grid = np.linspace(ar_lo, ar_hi, max(2, int(round((ar_hi - ar_lo) * 20)) + 1))
    res = [(AR, *ms.fuel_burn(AR, CD0, e, cT, ms.explicit_mass_law)) for AR in grid]
    ar_opt, fuel_min, mtow_opt = min(res, key=lambda x: x[1])
    b_opt = np.sqrt(ar_opt * S)
    m_wing = ms.explicit_mass_law(ar_opt, mtow_opt)
    CL = 0.97 * mtow_opt * ms.G / (0.5 * ms.PARAMS["rho"] * ms.PARAMS["V"]**2 * S)
    LD = ms.lift_to_drag(CL, ar_opt, CD0, e)
    rows.append(
        dict(
            scenario=name,
            AR_opt=round(float(ar_opt), 2),
            span_m=round(float(b_opt), 2),
            LD=round(float(LD), 2),
            m_wing_kg=round(float(m_wing), 1),
            MTOW_kg=round(float(mtow_opt), 1),
            fuel_kg=round(float(fuel_min), 1),
            note=note,
        )
    )

df = pd.DataFrame(rows)
f_ref = df.loc[df["scenario"] == "Reference AR=10 baseline", "fuel_kg"].iloc[0]
df["fuel_vs_AR10_pct"] = ((df["fuel_kg"] - f_ref) / f_ref * 100.0).round(2)

os.makedirs("tables", exist_ok=True)
df.to_csv("tables/span_scenarios_w10s3.csv", index=False)
print(df.to_string(index=False))
