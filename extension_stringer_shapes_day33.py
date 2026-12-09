import sizing as sz

shapes = {
    "Baseline (hw=50, bf=35 mm)": dict(hw=0.050, bf=0.035),
    "Larger   (hw=65, bf=45 mm)": dict(hw=0.065, bf=0.045),
}

print("AR | Baseline mass [kg] | N* | f_min  || Larger mass [kg] | N* | f_min  || Diff [%]")
print("-" * 88)
for AR in (8, 10, 12, 14):
    r1 = sz.size_wing(AR, 0.6, 0.12, **shapes["Baseline (hw=50, bf=35 mm)"])
    r2 = sz.size_wing(AR, 0.6, 0.12, **shapes["Larger   (hw=65, bf=45 mm)"])
    diff_pct = (r2["mass"] - r1["mass"]) / r1["mass"] * 100
    print(f"{AR:2d} | {r1['mass']:18.2f} | {r1['N_star']:2d} | {r1['f_min']:.4f} "
          f"|| {r2['mass']:16.2f} | {r2['N_star']:2d} | {r2['f_min']:.4f} || {diff_pct:+6.2f}%")
