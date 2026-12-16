"""Inversión radial, sin filtros, de los modos TE de una corriente de 1 A."""
from dataclasses import dataclass
import numpy as np
from scipy.special import j0, j1, roots_legendre
from parametros import D, K, SALIDA, DELTA, MU, R1, R2
from fem_espectral import espectro
from inductancias import delgada, dinamica


def disco(q, r):
    """Transformada del indicador de un disco uniforme, en m².

    q [m⁻¹], r [m]. El límite continuo en q=0 es πr².
    """
    x = q*r
    return np.pi*r*r*np.divide(2*j1(x), x, out=np.ones_like(x, float), where=x != 0)


def regla(bordes, orden, metodo):
    """Nodos y pesos adimensionales por panel en una variable real.

    bordes crecientes, orden puntos por panel. Gauss-Legendre o puntos
    medios compuestos, ambos sin evaluar extremos singulares.
    """
    if metodo == 'gauss':
        x, w = roots_legendre(orden)
    elif metodo == 'medio':
        x, w = (2*np.arange(orden)+1)/orden-1, np.full(orden, 2/orden)
    else:
        raise ValueError('Regla desconocida.')
    h = np.diff(bordes)[:, None]/2
    return (np.asarray(bordes[:-1])[:, None]+h*(1+x)).ravel(), (h*w).ravel()


def nodos(orden=12, corte=24, metodo='gauss'):
    """Devuelve q,p0 [m⁻¹] y pesos de i q dq/(4π p0) [m⁻¹].

    Propagantes q=K sen θ, evanescentes s=d sqrt(q²-K²). Se subdivide
    cerca de incidencia rasante y del pico de transmisión. corte es s_max.
    El jacobiano cancela 1/p0 sin evaluar q=K exactamente.
    """
    b = np.pi/2 - np.array([np.pi/2, .3, .03, .003, .0003, 0])
    t, wt = regla(b, orden, metodo)
    bordes = np.unique(np.r_[0, .0001, .001, .01, .1, .25,
                             np.arange(.5, corte, .5), corte])
    s, ws = regla(bordes[bordes <= corte], orden, metodo)
    return (np.r_[K*np.sin(t), np.hypot(K, s/D)],
            np.r_[K*np.cos(t), 1j*s/D],
            np.r_[1j*K*np.sin(t)*wt, ws/D]/(4*np.pi))


@dataclass
class Modos:
    """Una discretización de la integral radial con trazas T y reflexión B."""
    q: np.ndarray
    p: np.ndarray
    w: np.ndarray
    T: np.ndarray
    B: np.ndarray

    def pesos(self, r=R1, r2=None):
        """Coeficiente w q² D1 para Hz o μ0 w q² D1 D2 para M.

        Radios [m], sin propagar. Unidades A/m para I=1 A o H al integrar
        el detector. Modelo de corriente uniforme en espiras filiformes.
        """
        a = self.w*self.q**2*disco(self.q, r)
        return a if r2 is None else MU*a*disco(self.q, r2)

    def evaluar(self, z, x=0., r=R1, r2=None, libre=False):
        """Hz [A/m] o M compleja [H] con detector de radio r2 [m].

        z y x en m, vectores 1D. Devuelve matriz (len(z),len(x)). Exterior
        z≥Δ+d, o vacío libre para comparación directa a distancia |z|.
        J0 integra el ángulo azimutal y D2 integra TODO el disco receptor.
        """
        z, x = np.atleast_1d(z), np.atleast_1d(x)
        if not libre and np.min(z) < SALIDA-1e-14:
            raise ValueError('Detector dentro de la losa.')
        fase = np.exp(1j*np.outer(abs(z) if libre else z-D, self.p))
        a = self.pesos(r, r2)*(1. if libre else self.T)
        return (fase*a) @ j0(np.outer(self.q, x))

    def propia(self, distancia, r=R1):
        """Autoinductancia efectiva compleja [H] de control, nunca ajustada.

        distancia [m] del centro al plano cercano, radio r [m]. Suma a L
        externa el retardo de vacío y el campo reflejado con viaje doble.
        Misma reflexión por ambas caras por simetría de la losa.
        """
        fase = np.exp(2j*np.outer(np.atleast_1d(distancia), self.p))
        return delgada(r)+dinamica(r)+fase @ (self.pesos(r, r)*self.B)


def calcular(n=4096, orden=12, corte=24, metodo='gauss'):
    """Muestrea n elementos P1 por cada q de la regla dada, devuelve Modos.

    orden y corte adimensionales como en nodos. Sólo usa Maxwell discretizado.
    """
    q, p, w = nodos(orden, corte, metodo)
    return Modos(q, p, w, *espectro(q, n))
