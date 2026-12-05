"""sizing.py - reduced-order sizing of a CFRP wing box (STARTER MODEL).

What it does, in plain words
----------------------------
1. Draw the wing (geometry.py) and compute ultimate shear V and moment M (loads.py).
2. At every station find the lightest upper/lower cover (skin plies + stringer plies)
   that passes: strain limit 3500 microstrain, skin buckling between stringers,
   stringer column buckling over the rib pitch.
3. Size spar webs for shear strain, add minimum-gauge spar caps and aluminium ribs.
4. Group the stations into zones (thickness constant inside a zone, as in the base paper).
5. Scan the number of stringers N and keep the lightest wing -> N_star.
6. Repeat 1-5 until the wing mass used for weight relief matches the sized mass.

KNOWN SIMPLIFICATIONS (write them in your limitations section; extend if time allows):
 - smeared laminate, stacking order ignored; same laminate for skin, stringers and webs
 - no stringer crippling check, no spar-web shear buckling check
 - spar caps are fixed minimum-gauge strips; torsion is ignored
 - one global multiplier kappa stands for joints, fasteners and everything the model misses
"""
import numpy as np
from scipy.integrate import trapezoid

import materials as mat
from geometry import wing_geometry
import loads as ld

DEFAULTS = dict(
    n_min=8, n_min_st=8, N_range=tuple(range(6, 21)), f=(0.5, 0.4, 0.1),
    hw=0.050, bf=0.035,              # stringer web height / flange width [m] (ASSUMPTION)
    rib_pitch=0.75, t_rib=0.002, rib_area_factor=0.7,
    n_zones=4, spar_cap_width=0.05,
    kappa=1.0,                       # global calibration multiplier (freeze after calibrating)
    simple=False, simple_other_frac=0.30,   # Plan B: covers only, +30% for everything else
    x_fs=0.15, x_rs=0.65, k_h=0.9, loads={},
    n_stations=40,                   # use 100+ when you study f_min: 40 stations make it step in ~2% jumps
)


def _zone_max(arr, n_zones):
    """Replace values by the maximum inside each of n_zones groups of stations."""
    out = arr.copy()
    for idx in np.array_split(np.arange(len(arr)), n_zones):
        out[idx] = arr[idx].max()
    return out


def size_covers(Nx, w, N, par, pr):
    """Best (skin plies, stringer plies) per station for N stringers per cover."""
    tply = mat.T_PLY
    Ex, K = pr["Ex"], pr["K"]
    n_st = np.arange(par["n_min_st"], 91)[None, :]
    t_st = n_st * tply
    A_st = t_st * (par["hw"] + par["bf"])
    a = N * A_st / w[:, None]                       # smeared stringer thickness per cover [m]
    t_req = (Nx / (mat.EPS_ALLOW * Ex))[:, None]
    t_s0 = np.maximum(par["n_min"] * tply, t_req - a)
    sigma0 = Nx[:, None] / (t_s0 + a)
    pitch = (w / (N + 1))[:, None]
    t_buck = pitch * np.sqrt(sigma0 / K)            # from sigma_cr = K t^2 / p^2
    n_s = np.ceil(np.maximum(t_s0, t_buck) / tply - 1e-9)
    t_s = n_s * tply
    sigma = Nx[:, None] / (t_s + a)
    # stringer column buckling over one rib pitch (pinned-pinned, T-section alone)
    yc = par["hw"] * (par["hw"] / 2 + par["bf"]) / (par["hw"] + par["bf"])
    I_unit = par["hw"]**3 / 12 + par["hw"] * (par["hw"] / 2 - yc)**2 + par["bf"] * (par["hw"] - yc)**2
    Pcr = np.pi**2 * Ex * (I_unit * t_st) / par["rib_pitch"]**2
    ok = sigma * A_st <= Pcr
    m_span = 2 * mat.RHO_CFRP * (t_s * w[:, None] + N * A_st)     # both covers [kg/m]
    m_span = np.where(ok, m_span, np.inf)
    j = np.argmin(m_span, axis=1)
    i = np.arange(len(Nx))
    if not np.all(np.isfinite(m_span[i, j])):
        raise ValueError("No feasible stringer design: enlarge hw/bf or allow more plies")
    return n_s[i, j], n_st[0, j]


def wing_mass_given_loads(g, V, M, N, par, pr):
    """Mass per unit span [kg/m] for N stringers; returns arrays and the min-gauge area share."""
    tply = mat.T_PLY
    w, h, y = g["w"], g["h"], g["y"]
    Nx = M / (w * h)
    n_s, n_st = size_covers(Nx, w, N, par, pr)
    n_s_req = n_s.copy()                                   # requirement before zoning
    n_s = _zone_max(n_s, par["n_zones"])
    n_st = _zone_max(n_st, par["n_zones"])
    A_st = n_st * tply * (par["hw"] + par["bf"])
    m_cov = 2 * mat.RHO_CFRP * (n_s * tply * w + N * A_st)
    if par["simple"]:
        m_tot = m_cov * (1 + par["simple_other_frac"])
        parts = dict(covers=m_cov)
    else:
        q_web = V / (2 * h)                                      # shear flow per web [N/m]
        t_web = q_web / (pr["Gxy"] * 2 * mat.EPS_ALLOW)          # gamma_allow = 2 * 3500 ue
        n_web = _zone_max(np.maximum(par["n_min"], np.ceil(t_web / tply - 1e-9)), par["n_zones"])
        m_web = 2 * mat.RHO_CFRP * n_web * tply * h
        m_cap = 4 * mat.RHO_CFRP * par["spar_cap_width"] * par["n_min"] * tply * np.ones_like(y)
        m_rib = mat.RHO_AL * par["t_rib"] * par["rib_area_factor"] * w * h / par["rib_pitch"]
        m_tot = m_cov + m_web + m_cap + m_rib
        parts = dict(covers=m_cov, webs=m_web, caps=m_cap, ribs=m_rib)
    # f_min: share of cover area whose load-driven requirement is at (or below) minimum gauge.
    # It is measured BEFORE zoning, otherwise 4 big zones hide the light tip region.
    at_min = (n_s_req <= par["n_min"]).astype(float)
    f_min = trapezoid(w * at_min, y) / trapezoid(w, y)
    return m_tot, f_min, parts


def size_wing(AR, TR, tc, S=160.0, **overrides):
    """Size the wing box. Returns mass [kg, both wings, incl. kappa], N_star, f_min, details.

    Step 1: converge the wing-weight relief with a fixed stringer count (stable, no flip-flopping).
    Step 2: scan the stringer count once at the converged loads and keep the lightest wing.
    N_star is a flat optimum: neighbouring counts differ by only a few percent in mass."""
    par = {**DEFAULTS, **overrides}
    pr = mat.laminate_props(par["f"])
    g = wing_geometry(S=S, AR=AR, TR=TR, tc=tc, x_fs=par["x_fs"], x_rs=par["x_rs"], k_h=par["k_h"], n=par["n_stations"])
    WS = {**ld.DEFAULT_LOADS, **par["loads"]}["WS"]
    mtow = WS * S / ld.G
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
        m_wing = 0.7 * m_wing + 0.3 * new_mass        # strongly damped update (plies jump in whole steps)
    V, M = ld.ultimate_loads(g, m_wing, par["loads"])
    best = None
    for N in par["N_range"]:
        m_tot, f_min, parts = wing_mass_given_loads(g, V, M, N, par, pr)
        semi = trapezoid(m_tot, g["y"])
        if best is None or semi < best[0]:
            best = (semi, N, f_min, parts)
    return dict(mass=2 * best[0] * par["kappa"], N_star=best[1], f_min=best[2],
                converged=converged, iterations=it + 1,
                breakdown={k: 2 * par["kappa"] * trapezoid(v, g["y"]) for k, v in best[3].items()})


if __name__ == "__main__":
    import time
    t0 = time.perf_counter()
    r = size_wing(10, 0.6, 0.12)
    print(r, f"\n{time.perf_counter() - t0:.2f} s")
