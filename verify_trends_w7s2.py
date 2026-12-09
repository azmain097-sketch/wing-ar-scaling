import sizing as sz

KAPPA = 2.6

print("=== (a) Stringer optimum near 8 (AR=10) ===")
for k in (1.0, KAPPA):
    r_full = sz.size_wing(10, 0.6, 0.12, kappa=k)
    m_by_N = {N: sz.size_wing(10, 0.6, 0.12, kappa=k, N_range=(N,))["mass"] for N in (5, 8, 11, 15)}
    print(f"kappa={k}: N_star(6..20)={r_full['N_star']} ({r_full['mass']:.1f} kg) | "
          + ", ".join(f"N={N}: {m:.1f}" for N, m in m_by_N.items()))

print("\n=== (b) Rib count 22-31 (rib_pitch = 20 / (ribs - 1), kappa=2.6) ===")
rib_masses = []
for ribs in (22, 25, 28, 31):
    pitch = 20.0 / (ribs - 1)
    try:
        r = sz.size_wing(10, 0.6, 0.12, kappa=KAPPA, rib_pitch=pitch)
        rib_masses.append(r["mass"])
        print(f"ribs={ribs}, pitch={pitch:.3f} m -> mass={r['mass']:.1f} kg, N*={r['N_star']}")
    except ValueError as e:
        print(f"ribs={ribs}, pitch={pitch:.3f} m -> INFEASIBLE ({e})")
if len(rib_masses) >= 2:
    print(f"Feasible rib-count spread: {(max(rib_masses)-min(rib_masses))/min(rib_masses)*100:.2f}%")

print("\n=== (c) Front spar 10-25% chord (x_rs=0.65, kappa=2.6) ===")
for x_fs in (0.10, 0.15, 0.20, 0.25):
    try:
        r = sz.size_wing(10, 0.6, 0.12, kappa=KAPPA, x_fs=x_fs)
        print(f"x_fs={x_fs*100:.0f}% c (w={(0.65-x_fs)*100:.0f}% c) -> mass={r['mass']:.1f} kg, N*={r['N_star']}")
    except ValueError as e:
        print(f"x_fs={x_fs*100:.0f}% c -> INFEASIBLE ({e})")
