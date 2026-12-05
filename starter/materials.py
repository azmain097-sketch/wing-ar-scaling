"""materials.py - IM7/8552 CFRP and Al 7010-T651 (SI units: Pa, kg/m^3, m).
Properties from Table 2 of Ziakos & Cini (2026)."""
import numpy as np

E1, E2, G12, V12 = 158.51e9, 8.96e9, 4.68e9, 0.315   # ply moduli [Pa]
RHO_CFRP = 1590.0                                    # [kg/m^3]
T_PLY = 0.181e-3                                     # ply thickness [m]
EPS_ALLOW = 3500e-6                                  # strain allowable (+/-)
RHO_AL = 2810.0                                      # [kg/m^3]

_V21 = V12 * E2 / E1
_DEN = 1 - V12 * _V21
Q11, Q22, Q12, Q66 = E1 / _DEN, E2 / _DEN, V12 * E2 / _DEN, G12


def qbar(theta_deg):
    """Transformed reduced stiffness of one ply at angle theta (3x3, Pa)."""
    t = np.radians(theta_deg)
    m, n = np.cos(t), np.sin(t)
    q11 = Q11*m**4 + 2*(Q12 + 2*Q66)*m**2*n**2 + Q22*n**4
    q22 = Q11*n**4 + 2*(Q12 + 2*Q66)*m**2*n**2 + Q22*m**4
    q12 = (Q11 + Q22 - 4*Q66)*m**2*n**2 + Q12*(m**4 + n**4)
    q66 = (Q11 + Q22 - 2*Q12 - 2*Q66)*m**2*n**2 + Q66*(m**4 + n**4)
    return np.array([[q11, q12, 0.0], [q12, q22, 0.0], [0.0, 0.0, q66]])


def smeared_Q(f0=0.5, f45=0.4, f90=0.1):
    """Smeared laminate stiffness for a ply mix (stacking order ignored)."""
    return f0*qbar(0) + f45*0.5*(qbar(45) + qbar(-45)) + f90*qbar(90)


def laminate_props(f=(0.5, 0.4, 0.1)):
    """Return smeared stiffness Q, engineering moduli and the skin-buckling constant K.

    Skin buckling (long simply supported orthotropic panel of width p, thickness t):
        N_cr = K * t^3 / p^2   with  K = (2 pi^2 / 12) (sqrt(Q11 Q22) + Q12 + 2 Q66)
    """
    Q = smeared_Q(*f)
    a = np.linalg.inv(Q)
    K = (2*np.pi**2/12.0) * (np.sqrt(Q[0, 0]*Q[1, 1]) + Q[0, 1] + 2*Q[2, 2])
    return dict(Q=Q, Ex=1/a[0, 0], Ey=1/a[1, 1], Gxy=1/a[2, 2], K=K)


def skin_buckling_Ncr(t, p, props):
    """Critical running load [N/m] of a skin panel: thickness t, width p [m]."""
    return props["K"] * t**3 / p**2


if __name__ == "__main__":
    pr = laminate_props()
    print("Ex, Ey, Gxy [GPa]:", pr["Ex"]/1e9, pr["Ey"]/1e9, pr["Gxy"]/1e9)
