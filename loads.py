import numpy as np
from scipy.integrate import trapezoid, cumulative_trapezoid


def schrenk_lift(g, W_total, n_load):
    # Computes upward lift per unit span [N/m] by averaging chord-proportional and elliptic lift.
    pass


def shear_moment(y, q, point_loads=()):
    # Integrates net spanwise load from wingtip to root to get shear V(y) and bending moment M(y).
    pass


def net_load_case(g, m_wing, n_factor, p=None):
    # Subtracts structure, fuel, trailing-edge, and engine weights from lift, then computes V and M.
    pass


def ultimate_loads(g, m_wing, p=None):
    # Takes the worst absolute V and M envelope across +2.5g and -1.0g limit cases scaled by 1.5.
    pass