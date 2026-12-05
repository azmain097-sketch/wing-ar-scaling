"""geometry.py - wing planform and wing-box geometry (SI units: m)."""
import numpy as np


def wing_geometry(S=160.0, AR=10.0, TR=0.6, tc=0.12,
                  x_fs=0.15, x_rs=0.65, k_h=0.9, n=40):
    """Return a dict with span, chords and wing-box size at n stations (root -> tip).

    x_fs, x_rs : front / rear spar position as a fraction of local chord
    k_h        : box height = k_h * (t/c) * chord  (ASSUMPTION - record it in notes)
    """
    b = np.sqrt(AR * S)                      # span [m]
    s = b / 2                                # semi-span [m]
    c_root = 2 * S / (b * (1 + TR))          # root chord [m]
    c_tip = TR * c_root                      # tip chord [m]
    y = np.linspace(0, s, n)                 # stations along the semi-span [m]
    c = c_root * (1 - (1 - TR) * y / s)      # local chord [m]
    w = (x_rs - x_fs) * c                    # wing-box width [m]
    h = k_h * tc * c                         # wing-box height [m]
    return dict(S=S, AR=AR, TR=TR, tc=tc, b=b, s=s, c_root=c_root, c_tip=c_tip,
                y=y, c=c, w=w, h=h)


if __name__ == "__main__":
    g = wing_geometry()
    print("span, root chord, tip chord:", g["b"], g["c_root"], g["c_tip"])
