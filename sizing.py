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


def wing_mass_given_loads(g, V, M, N, par, pr):
    """Return (mass per unit span [kg/m], f_min, component breakdown dict) for N stringers."""
    tply = mat.T_PLY
    w, h, y = g["w"], g["h"], g["y"]

    # Size upper/lower covers at each station, then take the max ply count inside each spanwise zone
    Nx = M / (w * h)
    n_s, n_st = size_covers(Nx, w, N, par, pr)
    n_s_req = n_s.copy()                           # keep pre-zoning skin requirement for f_min
    n_s = _zone_max(n_s, par["n_zones"])
    n_st = _zone_max(n_st, par["n_zones"])
    A_st = n_st * tply * (par["hw"] + par["bf"])
    m_cov = 2 * mat.RHO_CFRP * (n_s * tply * w + N * A_st)

    if par["simple"]:
        # Plan B fallback: size covers only and add 30% for webs, caps, and ribs
        m_tot = m_cov * (1 + par["simple_other_frac"])
        parts = dict(covers=m_cov)
    else:
        # 2 spar webs share vertical shear V equally -> shear flow q_web = V / (2*h)
        q_web = V / (2 * h)
        t_web = q_web / (pr["Gxy"] * 2 * mat.EPS_ALLOW)  # shear strain limit gamma_allow = 2 * 3500 ue = 7000 ue
        n_web = _zone_max(np.maximum(par["n_min"], np.ceil(t_web / tply - 1e-9)), par["n_zones"])
        m_web = 2 * mat.RHO_CFRP * n_web * tply * h

        # 4 spar caps modelled as fixed minimum-gauge strips (0.05 m wide, n_min plies)
        m_cap = 4 * mat.RHO_CFRP * par["spar_cap_width"] * par["n_min"] * tply * np.ones_like(y)

        # Aluminium ribs smeared along span using rib_area_factor * w * h / rib_pitch
        m_rib = mat.RHO_AL * par["t_rib"] * par["rib_area_factor"] * w * h / par["rib_pitch"]

        m_tot = m_cov + m_web + m_cap + m_rib
        parts = dict(covers=m_cov, webs=m_web, caps=m_cap, ribs=m_rib)

    # f_min: share of cover area governed by min gauge BEFORE zoning (avoids 4 zones hiding light tips)
    at_min = (n_s_req <= par["n_min"]).astype(float)
    f_min = trapezoid(w * at_min, y) / trapezoid(w, y)
    return m_tot, f_min, parts


def size_wing(AR, TR, tc, S=160.0, **overrides):
    """Size wing box for (AR, TR, tc): converge weight relief, then scan stringer counts."""
    par = {**DEFAULTS, **overrides}
    pr = mat.laminate_props(par["f"])
    g = wing_geometry(
        S=S, AR=AR, TR=TR, tc=tc,
        x_fs=par["x_fs"], x_rs=par["x_rs"], k_h=par["k_h"], n=par["n_stations"],
    )
    WS = {**ld.DEFAULT_LOADS, **par["loads"]}["WS"]
    mtow = WS * S / ld.G

    # Step 1: converge wing-weight relief using fixed N0 = 10 stringers (avoids flip-flopping)
    N0 = 10
    m_wing = 0.12 * mtow
    converged = False
    for it in range(60):
        V, M = ld.ultimate_loads(g, m_wing, par["loads"])
        m_tot, _, _ = wing_mass_given_loads(g, V, M, N0, par, pr)
        new_mass = 2 * trapezoid(m_tot, g["y"]) * par["kappa"]
        if abs(new_mass - m_wing) / m_wing < 0.01:
            converged = True
            m_wing = new_mass
            break
        m_wing = 0.7 * m_wing + 0.3 * new_mass     # damped update since plies step discretely

    # Step 2: scan N_range at converged loads and keep the lightest wing -> N_star
    V, M = ld.ultimate_loads(g, m_wing, par["loads"])
    best = None
    for N in par["N_range"]:
        m_tot, f_min, parts = wing_mass_given_loads(g, V, M, N, par, pr)
        semi = trapezoid(m_tot, g["y"])
        if best is None or semi < best[0]:
            best = (semi, N, f_min, parts)

    return dict(
        mass=2 * best[0] * par["kappa"],
        N_star=best[1],
        f_min=best[2],
        converged=converged,
        iterations=it + 1,
        breakdown={k: 2 * par["kappa"] * trapezoid(v, g["y"]) for k, v in best[3].items()},
    )


if __name__ == "__main__":
    import time
    t0 = time.perf_counter()
    r = size_wing(10, 0.6, 0.12)
    print(r, f"\n{time.perf_counter() - t0:.2f} s")
