"""mission.py - drag polar, Breguet fuel fraction and a Monte Carlo skeleton.
mass_law(AR, mtow_kg) must be YOUR explicit wing-mass equation (from fit_equations.py).
Every number in PARAMS is a placeholder range: verify it (Raymer) and write the source down."""
import numpy as np

G = 9.81
PARAMS = dict(S=160.0, rho=0.38, V=230.0, R=3.5e6,           # m^2, kg/m^3, m/s, m (placeholders)
              payload=17000.0, other_oew=48000.0, reserve=0.05,   # kg (placeholders)
              CD0=(0.018, 0.025), e=(0.75, 0.90), cT=(1.4e-4, 1.8e-4))   # ranges (1/s for cT)

def lift_to_drag(CL, AR, CD0, e):
    return CL / (CD0 + CL**2 / (np.pi * AR * e))

def fuel_fraction(R, V, cT, LD):
    """Breguet jet range: R [m], V [m/s], cT [1/s]."""
    return 1 - np.exp(-R * cT / (V * LD))

def fuel_burn(AR, CD0, e, cT, mass_law, eps=0.0, P=PARAMS):
    """Close MTOW by fixed-point iteration (Option B: S fixed). Returns (fuel_kg, MTOW_kg)."""
    mtow = 98000.0
    for _ in range(100):
        m_wing = mass_law(AR, mtow) * (1 + eps)
        CL = 0.97 * mtow * G / (0.5 * P["rho"] * P["V"]**2 * P["S"])
        ff = fuel_fraction(P["R"], P["V"], cT, lift_to_drag(CL, AR, CD0, e))
        fuel = mtow * ff * (1 + P["reserve"])
        new = P["other_oew"] + m_wing + P["payload"] + fuel
        if abs(new - mtow) < 1.0:
            return fuel, new
        mtow = 0.5 * (mtow + new)
    return fuel, mtow

def monte_carlo(mass_law, sigma_fit=0.05, n=1000, seed=42, P=PARAMS):
    rng = np.random.default_rng(seed)
    AR_grid = np.linspace(8, 14, 61)
    out = []
    for _ in range(n):
        CD0, e, cT = (rng.uniform(*P[k]) for k in ("CD0", "e", "cT"))
        eps = rng.normal(0, sigma_fit)
        fuel = [fuel_burn(AR, CD0, e, cT, mass_law, eps, P)[0] for AR in AR_grid]
        out.append(AR_grid[int(np.argmin(fuel))])
    return np.median(out), np.percentile(out, [5, 95]), out
