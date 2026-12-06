"""sizing.py - reduced-order sizing of a CFRP transport wing box (SI units)."""
import numpy as np
from scipy.integrate import trapezoid

import materials as mat
from geometry import wing_geometry
import loads as ld

DEFAULTS = dict(
    n_min=8, n_min_st=8, N_range=tuple(range(6, 21)), f=(0.5, 0.4, 0.1),
    hw=0.050, bf=0.035,              # T-stringer web height and flange width [m] (ASSUMPTION)
    rib_pitch=0.75, t_rib=0.002, rib_area_factor=0.7,
    n_zones=4, spar_cap_width=0.05,
    kappa=1.0,                       # global calibration multiplier (freeze after calibrating)
    simple=False, simple_other_frac=0.30,   # Plan B fallback: covers only + 30%
    x_fs=0.15, x_rs=0.65, k_h=0.9, loads={},
    n_stations=40,
)


def _zone_max(arr, n_zones):
    """Replace station values by the maximum inside each of n_zones spanwise groups."""
    out = arr.copy()
    for idx in np.array_split(np.arange(len(arr)), n_zones):
        out[idx] = arr[idx].max()
    return out


def size_covers(Nx, w, N, par, pr):
    """Return lightest feasible (skin plies n_s, stringer plies n_st) per station for N stringers."""
    tply = mat.T_PLY
    Ex, K = pr["Ex"], pr["K"]

    # Scan candidate stringer ply counts (from n_min_st = 8 up to 90) across all stations at once
    n_st = np.arange(par["n_min_st"], 91)[None, :]
    t_st = n_st * tply
    A_st = t_st * (par["hw"] + par["bf"])           # cross-sectional area of one T-stringer [m^2]
    a = N * A_st / w[:, None]                       # smeared stringer thickness per cover [m]

    # Check 1: maximum strain <= 3500 microstrain -> minimum total cover thickness
    t_req = (Nx / (mat.EPS_ALLOW * Ex))[:, None]
    t_s0 = np.maximum(par["n_min"] * tply, t_req - a)

    # Check 2: local skin buckling between adjacent stringers (pitch p = w / (N + 1))
    sigma0 = Nx[:, None] / (t_s0 + a)
    pitch = (w / (N + 1))[:, None]
    t_buck = pitch * np.sqrt(sigma0 / K)            # from sigma_cr = K * t^2 / p^2
    n_s = np.ceil(np.maximum(t_s0, t_buck) / tply - 1e-9)
    t_s = n_s * tply

    # Check 3: Euler column buckling of one stringer over rib_pitch (pinned-pinned T-section)
    sigma = Nx[:, None] / (t_s + a)
    yc = par["hw"] * (par["hw"] / 2 + par["bf"]) / (par["hw"] + par["bf"])
    I_unit = (par["hw"]**3 / 12
              + par["hw"] * (par["hw"] / 2 - yc)**2
              + par["bf"] * (par["hw"] - yc)**2)
    Pcr = np.pi**2 * Ex * (I_unit * t_st) / par["rib_pitch"]**2
    ok = sigma * A_st <= Pcr

    # Pick the feasible (n_s, n_st) pair with lowest cover mass per unit span [kg/m]
    m_span = 2 * mat.RHO_CFRP * (t_s * w[:, None] + N * A_st)
    m_span = np.where(ok, m_span, np.inf)
    j = np.argmin(m_span, axis=1)
    i = np.arange(len(Nx))
    if not np.all(np.isfinite(m_span[i, j])):
        raise ValueError("No feasible stringer design: enlarge hw/bf or allow more plies")
    return n_s[i, j], n_st[0, j]
