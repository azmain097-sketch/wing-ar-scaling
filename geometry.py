import numpy as np
from scipy.integrate import trapezoid


def wing_geometry(S=160.0, AR=10.0, TR=0.6, tc=0.12,
                  x_fs=0.15, x_rs=0.65, k_h=0.9, n=40):
    """Return wing and wing-box geometry at n spanwise stations (root -> tip)."""
    b = np.sqrt(AR * S)                      # span [m]
    s = b / 2                                # semi-span [m]
    c_root = 2 * S / (b * (1 + TR))          # root chord [m]
    c_tip = TR * c_root                      # tip chord [m]
    y = np.linspace(0, s, n)                 # stations, root -> tip [m]
    c = c_root * (1 - (1 - TR) * y / s)      # local chord [m]
    w = (x_rs - x_fs) * c                    # box width [m]
    h = k_h * tc * c                         # box height [m]
    return dict(S=S, AR=AR, TR=TR, tc=tc, b=b, s=s,
                c_root=c_root, c_tip=c_tip, y=y, c=c, w=w, h=h)


if __name__ == "__main__":
    g = wing_geometry()
    print(g["b"], g["c_root"], g["c_tip"])
    print(2 * trapezoid(g["c"], g["y"]))     # should be 160.0