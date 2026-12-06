import numpy as np
import materials as mat


def test_smeared_laminate_properties():
    """Verify 0-deg Qbar_11 and smeared moduli for 50/40/10 and 60/30/10 ply mixes."""
    assert abs(mat.qbar(0)[0, 0] / 1e9 - 159.4) < 0.1

    pr50 = mat.laminate_props((0.5, 0.4, 0.1))
    assert abs(pr50["Ex"] / 1e9 - 92.4) < 0.2
    assert abs(pr50["Ey"] / 1e9 - 36.8) < 0.2
    assert abs(pr50["Gxy"] / 1e9 - 19.1) < 0.2

    pr60 = mat.laminate_props((0.6, 0.3, 0.1))
    assert abs(pr60["Ex"] / 1e9 - 105.8) < 0.2


def test_isotropic_buckling_coefficient_is_4():
    """Verify orthotropic buckling formula reduces to k_c = 4.0 for an isotropic plate."""
    E, nu, t, p = 70e9, 0.3, 0.002, 0.2
    Q = E / (1 - nu**2) * np.array([[1, nu, 0], [nu, 1, 0], [0, 0, (1 - nu) / 2]])
    K = (2 * np.pi**2 / 12.0) * (np.sqrt(Q[0, 0] * Q[1, 1]) + Q[0, 1] + 2 * Q[2, 2])
    D = E * t**3 / (12 * (1 - nu**2))
    k_c = (K * t**3 / p**2) / (np.pi**2 * D / p**2)
    assert abs(k_c - 4.0) < 1e-9
