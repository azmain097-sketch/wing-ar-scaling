"""mission.py - parabolic drag polar, Breguet fuel burn, MTOW closure, and Monte Carlo.

One-way mission coupling (Option B: wing area S = 160 m^2 fixed).
All values in PARAMS are justified against ISA (35,000 ft), Raymer (2018), and Ziakos & Cini (2026);
see notes/mission_assumptions.md for full sources.
"""
import numpy as np

G = 9.81

PARAMS = dict(
    S=160.0,                 # fixed planform area [m^2] (Ziakos & Cini, 2026)
    rho=0.380,               # ISA air density at 35,000 ft / 10,668 m [kg/m^3]
    V=231.0,                 # cruise speed M = 0.78 at 35,000 ft (a = 296.5 m/s) [m/s]
    R=5.0e6,                 # design range 5,000 km (~2,700 nmi medium/long narrowbody) [m]
    payload=19000.0,         # ~190 pax + baggage (~100 kg/pax, Raymer 2018) [kg]
    other_oew=46000.0,       # non-wing OEW (fuselage, tail, gear, propulsion, systems) [kg]
    reserve=0.06,            # 6% mission reserve & trapped-fuel allowance (Raymer 2018, Ch. 3)
    CD0=(0.018, 0.024),      # clean subsonic transport zero-lift drag range (Raymer 2018)
    e=(0.78, 0.88),          # Oswald span efficiency factor range (Raymer 2018)
    cT=(1.4e-4, 1.7e-4),     # high-bypass turbofan cruise TSFC ~0.50-0.61 1/h [1/s]
)


def lift_to_drag(CL, AR, CD0, e):
    """Return lift-to-drag ratio L/D from parabolic drag polar CD = CD0 + CL^2/(pi*AR*e)."""
    return CL / (CD0 + CL**2 / (np.pi * AR * e))


def fuel_fraction(R, V, cT, LD):
    """Return Breguet jet cruise fuel fraction 1 - exp(-R * cT / (V * L/D))."""
    return 1.0 - np.exp(-R * cT / (V * LD))


MTOW_REF = 6000.0 * 160.0 / G  # 97,859 kg structural reference MTOW (WS = 6000 N/m^2)


def explicit_mass_law(AR, mtow_kg, TR=0.6, tc=0.12):
    """Fitted Tier-1 power law from fit_equations.py scaled linearly with MTOW / MTOW_REF."""
    m_ref = 350.23 * (AR ** 1.0337) * (TR ** 0.3348) * (tc ** -0.6353)
    return m_ref * (mtow_kg / MTOW_REF)


def fuel_burn(AR, CD0, e, cT, mass_law, eps=0.0, P=PARAMS):
    """Close MTOW by damped fixed-point iteration (Option B: S fixed). Returns (fuel_kg, MTOW_kg)."""
    mtow = 98000.0
    for _ in range(100):
        m_wing = mass_law(AR, mtow) * (1.0 + eps)
        CL = 0.97 * mtow * G / (0.5 * P["rho"] * P["V"]**2 * P["S"])
        ff = fuel_fraction(P["R"], P["V"], cT, lift_to_drag(CL, AR, CD0, e))
        fuel = mtow * ff * (1.0 + P["reserve"])
        new = P["other_oew"] + m_wing + P["payload"] + fuel
        if abs(new - mtow) < 1.0:
            return fuel, new
        mtow = 0.5 * (mtow + new)
    return fuel, mtow


def monte_carlo(mass_law, sigma_fit=0.015, n=1500, seed=42, P=PARAMS):
    """Sample (CD0, e, cT, fit_error) over AR 8-14 and return median AR_opt and [5%, 95%] band."""
    rng = np.random.default_rng(seed)
    AR_grid = np.linspace(8.0, 14.0, 61)
    out = []
    for _ in range(n):
        CD0, e, cT = (rng.uniform(*P[k]) for k in ("CD0", "e", "cT"))
        eps = rng.normal(0.0, sigma_fit)
        fuel = [fuel_burn(AR, CD0, e, cT, mass_law, eps, P)[0] for AR in AR_grid]
        out.append(AR_grid[int(np.argmin(fuel))])
    return float(np.median(out)), np.percentile(out, [5, 95]), out
