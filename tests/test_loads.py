import numpy as np
from scipy.integrate import trapezoid
from geometry import wing_geometry
import loads as ld


def test_schrenk_lift_integrates_to_weight():
    """Verify Schrenk lift over both wings equals total weight W within 0.5%."""
    g = wing_geometry()
    W = 6000.0 * g["S"]
    assert abs(2 * trapezoid(ld.schrenk_lift(g, W, 1.0), g["y"]) / W - 1) < 0.005


def test_uniform_cantilever():
    """Verify root shear and moment for a 20 m uniform 1000 N/m cantilever."""
    y = np.linspace(0, 20.0, 41)
    V, M = ld.shear_moment(y, np.full_like(y, 1000.0))
    assert abs(V[0] - 20000.0) < 1e-6
    assert abs(M[0] - 200000.0) < 1e-6


def test_elliptic_root_moment():
    """Verify elliptic root moment matches analytical 4*L_semi*s/(3*pi) within 1%."""
    g = wing_geometry(n=400)
    s, b, W = g["s"], g["b"], 6000.0 * g["S"]
    q = (4 * W / (np.pi * b)) * np.sqrt(np.clip(1 - (g["y"] / s) ** 2, 0, None))
    _, M = ld.shear_moment(g["y"], q)
    exact = 4 * (W / 2) * s / (3 * np.pi)
    assert abs(M[0] / exact - 1) < 0.01