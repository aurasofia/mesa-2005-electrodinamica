"""Galerkin P1 de Maxwell TE. El vacío exterior se elimina mediante DtN."""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from scipy.linalg import solve_banded
from parametros import D, E, K, M, p0


def elemento(q, h, e=E, m=M):
    """Devuelve diagonal y acoplamiento del elemento lineal adimensional.

    q [m⁻¹], h=Δz/d, e y m relativos constantes por elemento. Integra
    exactamente a N'i N'j + c Ni Nj, con t=(z-Δ)/d. Por simetría bastan
    dos escalares para la matriz 2×2. Sin promediar materiales.
    """
    a, c = 1/m, (q*D)**2/m - (K*D)**2*e
    return a/h + c*h/3, -a/h + c*h/6


def ensamblar(diag, enlace, n, g, lado=0):
    """Suma n elementos idénticos y añade los dos operadores salientes.

    diag y enlace son los coeficientes locales adimensionales y g=i p0 d.
    lado=0 ó 1 elige incidencia de amplitud eléctrica unitaria por izquierda
    o derecha. Devuelve matriz dispersa en tres bandas y fuente sin unidades.
    Válido para una losa plana homogénea entre dos semiespacios de vacío.
    """
    if n < 1 or lado not in (0, 1):
        raise ValueError("Se necesitan n>=1 y lado=0 o 1.")
    if g == 0:
        raise ValueError("El punto rasante se excluye por cambio de variable.")
    ab = np.zeros((3, n+1), complex)
    ab[0, 1:] = ab[2, :-1] = enlace
    ab[1, :] = 2*diag
    ab[1, [0, -1]] = diag - g
    b = np.zeros(n+1, complex)
    b[lado*n] = -2*g
    return ab, b


def csc(ab):
    """Convierte las bandas adimensionales a CSC sin densificar ni aproximar."""
    return diags([ab[2, :-1], ab[1], ab[0, 1:]], [-1, 0, 1], format='csc')


def resolver_modo(q, n, e=E, m=M, lado=0, disperso=False, local=elemento):
    """Resuelve A u=b por LU tridiagonal o por LU dispersa CSC.

    q [m⁻¹], n celdas, e y m relativos, lado de entrada 0/1. local devuelve
    la contribución P1 o la del control de flujo FDFD. Devuelve u=Es/Einc
    nodal, bandas y b adimensionales. Se factoriza para cada q.
    """
    ab, b = ensamblar(*local(q, 1/n, e, m), n, 1j*p0(q)*D, lado)
    if disperso:
        u = spsolve(csc(ab), b, permc_spec='NATURAL')
    else:
        u = solve_banded((1, 1), ab, b, check_finite=False)
    if not np.isfinite(u).all():
        raise ArithmeticError("Solución no finita en q=%g" % q)
    return u, ab, b


def espectro(q, n, e=E, m=M, lado=0, local=elemento):
    """Calcula T y reflexión complejas de la losa a partir de trazas de u.

    q es un vector [m⁻¹]. n, e, m, lado y local como en resolver_modo.
    No se incluyen aún la fuente física ni los trayectos en vacío.
    """
    datos = np.empty((2, len(q)), complex)
    for j, k in enumerate(q):
        u = resolver_modo(k, n, e, m, lado, local=local)[0]
        datos[:, j] = u[(1-lado)*n], u[lado*n]-1
    return datos
