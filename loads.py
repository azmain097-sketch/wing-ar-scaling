import numpy as np
from scipy.integrate import trapezoid, cumulative_trapezoid

G = 9.81  # gravitational acceleration [m/s^2]

# Placeholder load assumptions (see notes/assumptions.md for sources)
DEFAULT_LOADS = dict(
    WS=6000.0,            # wing loading MTOW * g / S [N/m^2]
    fuel_frac=0.20,       # fuel mass in wing box / MTOW (both wings)
    fuel_span_frac=0.70,  # outer end of fuel tank as fraction of semi-span
    te_frac=0.03,         # trailing-edge + high-lift mass / MTOW (both wings)
    turboprop_mass=1500.0, turboprop_pos=0.30,              # inboard engine mass [kg] and y/s
    motor_mass=200.0, n_motors=5, motor_pos=(0.45, 0.95),   # outboard motors per semi-wing
    n_limit_pos=2.5, n_limit_neg=-1.0, ult=1.5,             # limit load factors and ultimate factor
)


def schrenk_lift(g, W_total, n_load):
    """Compute spanwise lift per unit span [N/m] using Schrenk's approximation."""
    # Unpack station positions, chords, total span, semi-span, and wing area from geometry dict
    y, c, b, s, S = g["y"], g["c"], g["b"], g["s"], g["S"]

    L = n_load * W_total  # total lift [N] = load factor * aircraft weight

    # Distribution 1: lift proportional to local chord (high where chord is wide)
    l_chord = L * c / S

    # Distribution 2: ideal elliptic lift (clip avoids sqrt of tiny negative rounding at y == s)
    l_ell = (4 * L / (np.pi * b)) * np.sqrt(np.clip(1 - (y / s) ** 2, 0, None))

    # Schrenk's rule: 50/50 average of chord-proportional and elliptic lift
    return 0.5 * (l_chord + l_ell)


def shear_moment(y, q, point_loads=()):
    """Compute shear V [N] and bending moment M [N m] by integrating from tip to root."""
    yr, qr = y[::-1], q[::-1]                          # flip arrays so integration starts at the free tip (V=0, M=0)
    V = cumulative_trapezoid(qr, x=-yr, initial=0.0)   # shear V(y) [N]; -yr increases positively from tip to root
    for yp, Pp in point_loads:
        V = V + Pp * (yp >= yr)                        # add point load Pp at stations inboard of yp
    M = cumulative_trapezoid(V, x=-yr, initial=0.0)    # bending moment M(y) [N m] = integral of shear
    return V[::-1], M[::-1]                            # flip back to root -> tip order


def net_load_case(g, m_wing, n_factor, p=None):
    """Compute shear V(y) and moment M(y) at load factor n_factor for wing mass m_wing [kg]."""
    p = {**DEFAULT_LOADS, **(p or {})}             # start with defaults, override any keys in p
    y, c, s, S = g["y"], g["c"], g["s"], g["S"]

    W = p["WS"] * S                                # total aircraft weight [N]
    mtow = W / G                                   # MTOW [kg]

    # 1g upward lift and downward distributed weights (weight relief reduces bending)
    lift1 = schrenk_lift(g, W, 1.0)                # 1g upward lift [N/m]
    w_struct = m_wing * G * c / S                  # wing-box structure weight [N/m]
    w_te = p["te_frac"] * mtow * G * c / S         # trailing-edge/high-lift weight [N/m]

    # Fuel carried inside wing box out to fuel_span_frac * s, proportional to c^2 (box area)
    c2 = np.where(y <= p["fuel_span_frac"] * s, c**2, 0.0)
    w_fuel = (p["fuel_frac"] * mtow / 2) * G * c2 / trapezoid(c2, y)

    # Scale net distributed load (upward lift minus downward weights) by load factor
    q = n_factor * (lift1 - w_struct - w_te - w_fuel)

    # Downward point loads from inboard turboprop + evenly spaced outboard motors
    pts = [(p["turboprop_pos"] * s, -n_factor * p["turboprop_mass"] * G)]
    for yp in np.linspace(p["motor_pos"][0], p["motor_pos"][1], int(p["n_motors"])):
        pts.append((yp * s, -n_factor * p["motor_mass"] * G))

    return shear_moment(y, q, pts)


def ultimate_loads(g, m_wing, p=None):
    """Return worst-case |V(y)| and |M(y)| envelope across +2.5g and -1.0g times 1.5."""
    pp = {**DEFAULT_LOADS, **(p or {})}
    Vp, Mp = net_load_case(g, m_wing, pp["n_limit_pos"] * pp["ult"], pp)
    Vn, Mn = net_load_case(g, m_wing, pp["n_limit_neg"] * pp["ult"], pp)
    return np.maximum(np.abs(Vp), np.abs(Vn)), np.maximum(np.abs(Mp), np.abs(Mn))


if __name__ == "__main__":
    from geometry import wing_geometry

    # 1. Uniform cantilever test (expect V[0] = 20000.0 N, M[0] = 200000.0 N m)
    y_u = np.linspace(0, 20.0, 41)
    V_u, M_u = shear_moment(y_u, np.full_like(y_u, 1000.0))
    print("Uniform cantilever V[0], M[0]:", V_u[0], M_u[0])

    # 2. Elliptic root moment test (expect ~0.997 at 40 stations, ~0.9999 at 400)
    for n in (40, 400):
        g = wing_geometry(n=n)
        s, b, W = g["s"], g["b"], 6000.0 * g["S"]
        q_ell = (4 * W / (np.pi * b)) * np.sqrt(np.clip(1 - (g["y"] / s) ** 2, 0, None))
        _, M_ell = shear_moment(g["y"], q_ell)
        exact = 4 * (W / 2) * s / (3 * np.pi)
        print(f"Elliptic ratio (n={n}): {M_ell[0] / exact:.4f}")