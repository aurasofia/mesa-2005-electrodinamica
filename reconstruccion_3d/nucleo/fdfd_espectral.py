"""FDFD conservativo con volúmenes de control truncados en las dos caras."""
from parametros import D, E, K, M
from fem_espectral import resolver_modo


def celda(q, h, e=E, m=M):
    """Balance de flujos a(u_j-u_{j+1})/h y término local c h u_j/2.

    q [m⁻¹], h paso relativo, e,m relativos por intervalo. Devuelve los
    coeficientes diagonal y vecino por cada media celda, sin unidades.
    Dos aportes dan la ecuación centrada interior. El flujo exterior se
    incorpora por DtN en la otra mitad de los nodos de frontera.
    """
    flujo = 1/(m*h)
    reaccion = (q*D)**2/m - (K*D)**2*e
    return flujo + reaccion*h/2, -flujo


def fdfd(q, n, e=E, m=M):
    """Campo TE nodal/Einc para q [m⁻¹], n intervalos, e,m relativos.

    Usa el mismo almacenamiento y fronteras que Galerkin, pero balancea
    flujos con reacción nodal (equivalente a masa concentrada).
    """
    return resolver_modo(q, n, e, m, local=celda)[0]
