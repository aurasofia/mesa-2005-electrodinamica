"""Geometría e hipótesis fijas del problema de Mesa. Todo en SI."""
import numpy as np
from scipy.constants import c, mu_0 as MU, epsilon_0 as EPS

F = 3e9
W = 2*np.pi*F
K = W/c
D = 4e-3
DELTA = D/2
SALIDA = DELTA + D
R1 = R2 = 5e-3
HILO = 2e-4
Z0 = 50.
E = M = -1 + .001j
CARGAS = (0, 100, 500, 1000, 5000)


def raiz(x):
    """Devuelve kz en m⁻¹ a partir de k²-q² (m⁻²) para exp(i kz z-iωt).

    Rama de atenuación positiva. El exterior es vacío. Para la losa doble
    negativa se usa el límite con pérdidas, lo que determina Re(kz)<0.
    """
    p = np.sqrt(np.asarray(x, complex))
    return np.where(p.imag < 0, -p, p)


def p0(q):
    """Número de onda axial saliente (m⁻¹) en vacío para q real en m⁻¹."""
    return raiz((K-q)*(K+q))
