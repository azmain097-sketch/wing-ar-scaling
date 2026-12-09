import numpy as np
from geometry import wing_geometry
import loads as ld
import materials as mat
import sizing as sz


def test_mass_increases_with_aspect_ratio():
    """Verify sized mass increases monotonically across AR = 8, 10, 12, 14."""
    masses = [sz.size_wing(AR, 0.6, 0.12)["mass"] for AR in (8, 10, 12, 14)]
    assert all(b > a for a, b in zip(masses, masses[1:]))


def test_minimum_gauge_is_respected_and_f_min_in_range():
    """Verify f_min is in [0, 1], mass > 0, and N_star is in [6, 20]."""
    r = sz.size_wing(10, 0.6, 0.12)
    assert 0.0 <= r["f_min"] <= 1.0 and r["mass"] > 0 and 6 <= r["N_star"] <= 20


def test_hand_checked_station_within_1_percent():
    """Verify 41% semi-span cover thickness matches hand Nx/(eps*Ex) within 1%."""
    g = wing_geometry()
    _, M = ld.ultimate_loads(g, m_wing=5000.0)
    Nx = M / (g["w"] * g["h"])
    par = sz.DEFAULTS
    pr = mat.laminate_props(par["f"])
    n_s, n_st = sz.size_covers(Nx, g["w"], 8, par, pr)
    idx = int(np.argmin(np.abs(g["y"] - 0.4 * g["s"])))
    t_code = n_s[idx] * mat.T_PLY + 8 * n_st[idx] * mat.T_PLY * (par["hw"] + par["bf"]) / g["w"][idx]
    t_hand = Nx[idx] / (mat.EPS_ALLOW * pr["Ex"])
    assert abs(t_code - t_hand) / t_hand < 0.01


def test_calibrated_ar_sweep_runs_cleanly():
    """Verify calibrated (kappa=2.6) AR 8-14 sweep runs with positive mass and mostly converges."""
    res = [sz.size_wing(AR, 0.6, 0.12, kappa=2.6) for AR in range(8, 15)]
    assert all(r["mass"] > 0 for r in res)
    assert sum(r["converged"] for r in res) >= 5


def test_calibrated_mass_rises_monotonically_with_ar():
    """Verify calibrated (kappa=2.6) wing mass rises strictly across AR = 8..14."""
    masses = [sz.size_wing(AR, 0.6, 0.12, kappa=2.6)["mass"] for AR in range(8, 15)]
    assert all(b > a for a, b in zip(masses, masses[1:]))


def test_minimum_gauge_plies_respected_at_all_stations():
    """Verify skin/stringer plies never drop below minimum gauge for n_min = 4, 8, 12."""
    g = wing_geometry(n=100)
    _, M = ld.ultimate_loads(g, m_wing=12000.0)
    Nx = M / (g["w"] * g["h"])
    pr = mat.laminate_props(sz.DEFAULTS["f"])
    for n_min in (4, 8, 12):
        par = {**sz.DEFAULTS, "n_min": n_min}
        n_s, n_st = sz.size_covers(Nx, g["w"], 8, par, pr)
        assert np.all(n_s >= n_min)
        assert np.all(n_st >= par["n_min_st"])
    f_vals = [sz.size_wing(10, 0.6, 0.12, n_min=nm, n_stations=100, kappa=2.6)["f_min"] for nm in (4, 8, 12)]
    assert f_vals[0] < f_vals[1] < f_vals[2]
