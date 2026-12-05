import numpy as np
from scipy.integrate import trapezoid
from geometry import wing_geometry


def test_span_and_chords():
    """Verify span, root chord, and tip chord for the AR=10 reference wing."""
    g = wing_geometry(S=160.0, AR=10.0, TR=0.6)
    assert abs(g["b"] - 40.0) < 1e-9
    assert abs(g["c_root"] - 5.0) < 1e-9
    assert abs(g["c_tip"] - 3.0) < 1e-9


def test_area_equals_S():
    """Verify trapezoidal integration of local chord gives S = 160 m^2."""
    g = wing_geometry(S=160.0, AR=10.0, TR=0.6)
    area = 2 * trapezoid(g["c"], g["y"])
    assert abs(area - 160.0) / 160.0 < 1e-3