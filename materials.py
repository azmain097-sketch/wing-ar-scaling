import numpy as np

# IM7/8552 CFRP and Al 7010-T651 properties (Ziakos & Cini, 2026, Table 2; SI units)
E1, E2, G12, V12 = 158.51e9, 8.96e9, 4.68e9, 0.315   # ply moduli [Pa] and Poisson ratio
RHO_CFRP = 1590.0                                    # CFRP density [kg/m^3]
T_PLY = 0.181e-3                                     # single ply thickness [m]
EPS_ALLOW = 3500e-6                                  # +/- strain allowable
RHO_AL = 2810.0                                      # aluminium rib density [kg/m^3]

# Minor Poisson ratio and 0-deg ply reduced stiffness matrix Q (plane stress)
_V21 = V12 * E2 / E1
_DEN = 1 - V12 * _V21
Q11, Q22, Q12, Q66 = E1 / _DEN, E2 / _DEN, V12 * E2 / _DEN, G12


def qbar(theta_deg):
    """Return 3x3 transformed reduced stiffness matrix [Pa] for a ply at theta_deg."""
    t = np.radians(theta_deg)
    m, n = np.cos(t), np.sin(t)
    q11 = Q11*m**4 + 2*(Q12 + 2*Q66)*m**2*n**2 + Q22*n**4
    q22 = Q11*n**4 + 2*(Q12 + 2*Q66)*m**2*n**2 + Q22*m**4
    q12 = (Q11 + Q22 - 4*Q66)*m**2*n**2 + Q12*(m**4 + n**4)
    q66 = (Q11 + Q22 - 2*Q12 - 2*Q66)*m**2*n**2 + Q66*(m**4 + n**4)
    return np.array([[q11, q12, 0.0], [q12, q22, 0.0], [0.0, 0.0, q66]])


def smeared_Q(f0=0.5, f45=0.4, f90=0.1):
    """Return smeared laminate stiffness [Pa] by averaging ply fractions (ignores stacking order)."""
    return f0 * qbar(0) + f45 * 0.5 * (qbar(45) + qbar(-45)) + f90 * qbar(90)


def laminate_props(f=(0.5, 0.4, 0.1)):
    """Return smeared Q, engineering moduli (Ex, Ey, Gxy), and skin-buckling constant K."""
    Q = smeared_Q(*f)
    a = np.linalg.inv(Q)  # compliance matrix: 1/a_ii gives effective laminate engineering moduli
    # Simply supported long orthotropic plate buckling constant: N_cr = K * t^3 / p^2
    K = (2 * np.pi**2 / 12.0) * (np.sqrt(Q[0, 0] * Q[1, 1]) + Q[0, 1] + 2 * Q[2, 2])
    return dict(Q=Q, Ex=1 / a[0, 0], Ey=1 / a[1, 1], Gxy=1 / a[2, 2], K=K)


def skin_buckling_Ncr(t, p, props):
    """Return critical compressive buckling load N_cr [N/m] for skin thickness t and stringer pitch p [m]."""
    return props["K"] * t**3 / p**2


if __name__ == "__main__":
    print(f"Qbar_11 (0 deg) = {qbar(0)[0, 0] / 1e9:.2f} GPa")
    for name, mix in [("50/40/10", (0.5, 0.4, 0.1)), ("60/30/10", (0.6, 0.3, 0.1))]:
        pr = laminate_props(mix)
        print(f"{name}: Ex={pr['Ex']/1e9:.2f} GPa, Ey={pr['Ey']/1e9:.2f} GPa, Gxy={pr['Gxy']/1e9:.2f} GPa")
