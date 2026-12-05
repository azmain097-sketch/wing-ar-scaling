"""loads.py - Schrenk lift, weight relief, shear force and bending moment.
SI units. All mass/position values in DEFAULT_LOADS are PLACEHOLDERS: justify and record them."""
import numpy as np
from scipy.integrate import trapezoid, cumulative_trapezoid

G = 9.81
DEFAULT_LOADS = dict(
    WS=6000.0,            # wing loading MTOW*g/S [N/m^2]
    fuel_frac=0.20,       # fuel mass in wing box / MTOW (both wings)
    fuel_span_frac=0.70,  # fuel carried out to this fraction of the semi-span
    te_frac=0.03,         # trailing edge + high-lift mass / MTOW (both wings)
    turboprop_mass=1500.0, turboprop_pos=0.30,        # kg per semi-wing, fraction of s
    motor_mass=200.0, n_motors=5, motor_pos=(0.45, 0.95),
    n_limit_pos=2.5, n_limit_neg=-1.0, ult=1.5,
)


def schrenk_lift(g, W_total, n_load):
    """Lift per unit span [N/m] at each station (average of elliptic and chord-proportional)."""
    y, c, b, s, S = g["y"], g["c"], g["b"], g["s"], g["S"]
    L = n_load * W_total
    l_chord = L * c / S
    l_ell = (4 * L / (np.pi * b)) * np.sqrt(np.clip(1 - (y / s) ** 2, 0, None))
    return 0.5 * (l_chord + l_ell)


def shear_moment(y, q, point_loads=()):
    """Shear V [N] and bending moment M [N m] from net upward load q [N/m].

    point_loads: list of (y_i, P_i), P_i = net upward force [N] (engines are negative).
    Integrates from the tip inward: shear at a station = net load outboard of it."""
    yr, qr = y[::-1], q[::-1]
    V = cumulative_trapezoid(qr, x=-yr, initial=0.0)
    for yp, Pp in point_loads:
        V = V + Pp * (yp >= yr)
    M = cumulative_trapezoid(V, x=-yr, initial=0.0)
    return V[::-1], M[::-1]


def net_load_case(g, m_wing, n_factor, p=None):
    """V(y), M(y) at load factor n_factor for a wing structural mass m_wing [kg, both wings]."""
    p = {**DEFAULT_LOADS, **(p or {})}
    y, c, s, S = g["y"], g["c"], g["s"], g["S"]
    W = p["WS"] * S                      # MTOW weight [N]
    mtow = W / G                         # [kg]
    lift1 = schrenk_lift(g, W, 1.0)      # 1 g lift [N/m]
    w_struct = m_wing * G * c / S        # wing structure weight per span [N/m]
    w_te = p["te_frac"] * mtow * G * c / S
    c2 = np.where(y <= p["fuel_span_frac"] * s, c**2, 0.0)
    w_fuel = (p["fuel_frac"] * mtow / 2) * G * c2 / trapezoid(c2, y)
    q = n_factor * (lift1 - w_struct - w_te - w_fuel)
    pts = [(p["turboprop_pos"] * s, -n_factor * p["turboprop_mass"] * G)]
    for yp in np.linspace(p["motor_pos"][0], p["motor_pos"][1], int(p["n_motors"])):
        pts.append((yp * s, -n_factor * p["motor_mass"] * G))
    return shear_moment(y, q, pts)


def ultimate_loads(g, m_wing, p=None):
    """Return (V, M) envelope [absolute values] over the +2.5 g and -1 g cases, times 1.5."""
    pp = {**DEFAULT_LOADS, **(p or {})}
    Vp, Mp = net_load_case(g, m_wing, pp["n_limit_pos"] * pp["ult"], pp)
    Vn, Mn = net_load_case(g, m_wing, pp["n_limit_neg"] * pp["ult"], pp)
    return np.maximum(np.abs(Vp), np.abs(Vn)), np.maximum(np.abs(Mp), np.abs(Mn))
