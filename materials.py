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


if __name__ == "__main__":
    print(f"Qbar_11 (0 deg) = {qbar(0)[0, 0] / 1e9:.2f} GPa")  # expect ~159.4 GPa
