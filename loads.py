import numpy as np
from scipy.integrate import trapezoid, cumulative_trapezoid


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
    # Integrates net spanwise load from wingtip to root to get shear V(y) and bending moment M(y).
    pass


def net_load_case(g, m_wing, n_factor, p=None):
    # Subtracts structure, fuel, trailing-edge, and engine weights from lift, then computes V and M.
    pass


def ultimate_loads(g, m_wing, p=None):
    # Takes the worst absolute V and M envelope across +2.5g and -1.0g limit cases scaled by 1.5.
    pass


if __name__ == "__main__":
    from geometry import wing_geometry
    import starter.loads as starter_loads

    g = wing_geometry()
    W = 6000.0 * g["S"]                        # 1g weight [N] at WS = 6000 N/m^2

    my_lift = schrenk_lift(g, W, 1.0)
    ref_lift = starter_loads.schrenk_lift(g, W, 1.0)

    print("Max diff vs starter:", np.max(np.abs(my_lift - ref_lift)))
    total_lift = 2 * trapezoid(my_lift, g["y"])
    rel_err = abs(total_lift - W) / W * 100
    print(f"Integrated lift: {total_lift:.1f} N vs W = {W:.1f} N (error: {rel_err:.3f}%)")