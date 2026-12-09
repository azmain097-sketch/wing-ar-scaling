import sizing as sz

TARGET_MASS_KG = 12700.0  # midpoint of ~12.6-12.8 t in Ziakos & Cini (2026)

base = sz.size_wing(10, 0.6, 0.12, kappa=1.0)
kappa_exact = TARGET_MASS_KG / base["mass"]
kappa_frozen = round(kappa_exact, 2)  # 2.58

print(f"Uncalibrated AR=10 mass: {base['mass']:.2f} kg ({base['mass']/1000:.3f} t)")
print(f"Exact kappa = {kappa_exact:.4f} -> frozen KAPPA = {kappa_frozen}")

print("\nEffect of kappa on AR = 8, 10, 12, 14 (kappa=1.0 vs kappa=2.58):")
for AR in (8, 10, 12, 14):
    r1 = sz.size_wing(AR, 0.6, 0.12, kappa=1.0)
    rk = sz.size_wing(AR, 0.6, 0.12, kappa=kappa_frozen)
    print(f"AR={AR:2d} | k=1.0: mass={r1['mass']/1000:.3f} t, N*={r1['N_star']:2d}, f_min={r1['f_min']:.4f} "
          f"|| k={kappa_frozen}: mass={rk['mass']/1000:.3f} t, N*={rk['N_star']:2d}, f_min={rk['f_min']:.4f}")

print("\nCan defensible single-parameter changes explain kappa ~ 2.58?")
cases = [
    ("Baseline (WS=6000, fuel=0.20, k_h=0.9, tc=0.12)", dict(tc=0.12, k_h=0.9, loads={})),
    ("Higher wing loading (WS=6500 N/m^2)",              dict(tc=0.12, k_h=0.9, loads={"WS": 6500.0})),
    ("Lower fuel relief (fuel_frac=0.10)",               dict(tc=0.12, k_h=0.9, loads={"fuel_frac": 0.10})),
    ("Shallower box (k_h=0.8)",                          dict(tc=0.12, k_h=0.8, loads={})),
    ("Thinner airfoil (t/c=0.10)",                       dict(tc=0.10, k_h=0.9, loads={})),
    ("Combined (WS=6500, fuel=0.10, k_h=0.8, tc=0.10)",  dict(tc=0.10, k_h=0.8, loads={"WS": 6500.0, "fuel_frac": 0.10})),
]
for label, kw in cases:
    r = sz.size_wing(10, 0.6, kw["tc"], k_h=kw["k_h"], loads=kw["loads"], kappa=1.0)
    k_need = TARGET_MASS_KG / r["mass"]
    print(f"{label:50s} -> mass={r['mass']/1000:.3f} t, needed kappa={k_need:.2f}")
