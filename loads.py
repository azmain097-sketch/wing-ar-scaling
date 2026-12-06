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
    """Compute shear V [N] and bending moment M [N m] by integrating from tip to root."""
    yr, qr = y[::-1], q[::-1]                          # flip arrays so integration starts at the free tip (V=0, M=0)
    V = cumulative_trapezoid(qr, x=-yr, initial=0.0)   # shear V(y) [N]; -yr increases positively from tip to root
    for yp, Pp in point_loads:
        V = V + Pp * (yp >= yr)                        # add point load Pp at stations inboard of yp
    M = cumulative_trapezoid(V, x=-yr, initial=0.0)    # bending moment M(y) [N m] = integral of shear
    return V[::-1], M[::-1]                            # flip back to root -> tip order


def net_load_case(g, m_wing, n_factor, p=None):
    # Subtracts structure, fuel, trailing-edge, and engine weights from lift, then computes V and M.
    pass


def ultimate_loads(g, m_wing, p=None):
    # Takes the worst absolute V and M envelope across +2.5g and -1.0g limit cases scaled by 1.5.
    pass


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