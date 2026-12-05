"""Starter tests. Run with:  python -m pytest -v"""
import numpy as np
from scipy.integrate import trapezoid
from geometry import wing_geometry
import materials as mat
import loads as ld
import sizing as sz


def test_geometry_reference_wing():
    g = wing_geometry(S=160.0, AR=10.0, TR=0.6)
    assert abs(g["b"] - 40.0) < 1e-9 and abs(g["c_root"] - 5.0) < 1e-9 and abs(g["c_tip"] - 3.0) < 1e-9
    assert abs(2 * trapezoid(g["c"], g["y"]) - 160.0) / 160.0 < 1e-3


def test_schrenk_lift_integrates_to_weight():
    g = wing_geometry()
    W = 6000.0 * 160.0
    assert abs(2 * trapezoid(ld.schrenk_lift(g, W, 1.0), g["y"]) / W - 1) < 0.005


def test_uniform_cantilever():
    y = np.linspace(0, 20, 41)
    V, M = ld.shear_moment(y, np.full_like(y, 1000.0))
    assert abs(V[0] - 20000.0) < 1e-6 and abs(M[0] - 200000.0) < 1e-6


def test_elliptic_root_moment():
    g = wing_geometry(n=400)
    s, b, W = g["s"], g["b"], 6000.0 * 160.0
    q = (4 * W / (np.pi * b)) * np.sqrt(1 - (g["y"] / s) ** 2)
    _, M = ld.shear_moment(g["y"], q)
    exact = 4 * (W / 2) * s / (3 * np.pi)
    assert abs(M[0] / exact - 1) < 0.01


def test_smeared_laminate_properties():
    pr = mat.laminate_props((0.5, 0.4, 0.1))
    assert abs(mat.qbar(0)[0, 0] / 1e9 - 159.4) < 0.1
    assert abs(pr["Ex"] / 1e9 - 92.4) < 0.2 and abs(pr["Gxy"] / 1e9 - 19.1) < 0.2


def test_isotropic_buckling_coefficient_is_4():
    E, nu, t, p = 70e9, 0.3, 0.002, 0.2
    Q = E / (1 - nu**2) * np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu) / 2]])
    K = (2 * np.pi**2 / 12) * (np.sqrt(Q[0, 0] * Q[1, 1]) + Q[0, 1] + 2 * Q[2, 2])
    D = E * t**3 / (12 * (1 - nu**2))
    assert abs(K * t**3 / p**2 / (np.pi**2 * D / p**2) - 4.0) < 1e-9


def test_mass_increases_with_aspect_ratio():
    m = [sz.size_wing(AR, 0.6, 0.12)["mass"] for AR in (8, 10, 12, 14)]
    assert all(b > a for a, b in zip(m, m[1:]))


def test_minimum_gauge_is_respected_and_f_min_in_range():
    r = sz.size_wing(10, 0.6, 0.12)
    assert 0.0 <= r["f_min"] <= 1.0 and r["mass"] > 0 and 6 <= r["N_star"] <= 20
