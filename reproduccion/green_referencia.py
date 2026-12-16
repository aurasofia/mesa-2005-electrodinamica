"""Sólo control analítico. Este módulo no interviene en el cálculo de mapas."""
import numpy as np
from parametros import K, D, E, M, MU, W, p0, raiz


def factores(q, e=E, m=M):
    """Factoriza el denominador de (3) para q [m⁻¹], e,m relativos.

    Devuelve p0,p [m⁻¹], exp(i p d) y denominador reescalado [m⁻²].
    La raíz interior pasiva evita exponenciales crecientes. Para la suma
    casi nula usa (p+m p0)(p-m p0)=K²m(e-m)+q²(m²-1).
    """
    b = p0(q)
    p = raiz(K*K*e*m-q*q)
    f = np.exp(1j*p*D)
    suma, dif = p+m*b, p-m*b
    usar = abs(suma) < .1*abs(dif)
    suma = np.where(usar, (K*K*m*(e-m)+q*q*(m-1)*(m+1))/np.where(usar,dif,1), suma)
    return b, p, f, (suma-dif*f)*(suma+dif*f)


def transferencia(q, e=E, m=M):
    """TE de cara a cara T (sin unidades), por continuidad, q en m⁻¹."""
    b, p, f, den = factores(q, e, m)
    return 4*m*b*p*f/den


def green(q, z, e=E, m=M):
    """Hz espectral / (I D1) [m⁻¹] por Maxwell para z ≥ Δ+d [m], q [m⁻¹].

    Referencia de incidencia desde la izquierda con ambos vacíos incluidos.
    Se ha cancelado el factor p0 antes de evaluar. No usar el punto rasante.
    """
    b, p, f, den = factores(q, e, m)
    return 2j*q*q*m*p*f*np.exp(1j*b*(z-D))/den


def impresa_3(q, z, e=E, m=M):
    """Transcripción factorizada literal de Mesa (3), β0=p0, β=p.

    q [m⁻¹], z [m], e,m relativos. Resultado de unidades A² m/(V² s)
    al usar μ absoluta, incompatible con Hz/(I D1). Sólo para diagnóstico:
    su fase exterior crece para evanescentes. Se rechazan exponentes >600.
    """
    b, p, _, den = factores(q, e, m)
    arg = 1j*(p*D-b*(z+D))
    if np.any(arg.real > 600):
        raise OverflowError("Crecimiento de la expresión impresa en el vacío.")
    return 2*q*q*p*np.exp(arg)/(W*MU**2*den)
