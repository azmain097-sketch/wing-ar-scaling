import numpy as np
from scipy.integrate import cumulative_trapezoid


def shear_moment(y, q, point_loads=()):
    """Compute shear V [N] and bending moment M [N m] from net upward load q [N/m]."""
    # A wing is a cantilever beam: at the free tip (y = s), shear and moment are known to be 0.
    # At the root (y = 0) they are unknown, so we must integrate inward from tip -> root.
    yr = y[::-1]  # reverse station positions so index 0 is the tip (y = s) and the end is the root (y = 0)
    qr = q[::-1]  # reverse the load array to match tip -> root order

    # Walking tip -> root makes yr decrease (20 -> 0), which would give negative steps and flip the sign.
    # Passing x=-yr flips the coordinate to -20 -> 0 so x increases positively as we move inward.
    V = cumulative_trapezoid(qr, x=-yr, initial=0.0)  # shear V(y) [N], starting at V(tip) = 0

    # Add any point loads (like engines, negative if pulling down) at all stations inboard of yp (yp >= yr)
    for yp, Pp in point_loads:
        V = V + Pp * (yp >= yr)

    # Bending moment is the integral of shear from the free tip inward, starting at M(tip) = 0
    M = cumulative_trapezoid(V, x=-yr, initial=0.0)  # bending moment M(y) [N m]

    # Reverse both arrays back to root -> tip order so V[0] and M[0] are the root values
    return V[::-1], M[::-1]


# Test against hand calculation: uniform load q = 1000 N/m over s = 20 m
s = 20.0
y = np.linspace(0, s, 41)        # 41 stations from root (0 m) to tip (20 m)
q = np.full_like(y, 1000.0)      # constant upward load of 1000 N/m along the semi-span
V, M = shear_moment(y, q)

print(V[0], M[0])                # root values: expect 20000.0 N and 200000.0 N m