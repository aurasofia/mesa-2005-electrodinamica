"""Autoinductancia cuasiestática y correcciones dinámicas de control."""
import numpy as np
from scipy.integrate import quad
from parametros import R1, HILO, K, MU


def delgada(r=R1, a=HILO):
    """L [H] externa de espira delgada de radio r e hilo a [m], a≪r.

    Corriente superficial de alta frecuencia. Se omite inductancia interna.
    """
    return MU*r*(np.log(8*r/a)-2)


def neumann(r=R1, a=HILO, k=0.):
    """Integral regularizada de Neumann [H] a distancia axial a [m].

    Radios iguales r [m], k [m⁻¹]. Reemplaza la sección del hilo por una
    separación geométrica a. Es un control de la asíntota, no una solución
    del perfil de corriente en el metal. Se explota la simetría angular.
    """
    def nucleo(t):
        """Integrando angular cos(t) exp(ikℓ)/ℓ, en m⁻¹, t en radianes."""
        l = np.hypot(2*r*np.sin(t/2), a)
        return np.cos(t)*np.exp(1j*k*l)/l
    return MU*r*r*quad(nucleo, 0, np.pi, complex_func=True, epsrel=1e-11)[0]


def dinamica(r=R1):
    """Corrección propia libre [H] por retardo a K para radio r [m].

    Resta el kernel estático ANTES de integrar el filamento ideal. El límite
    es iK. La parte imaginaria reproduce la radiación de la espira uniforme.
    """
    def diferencia(t):
        """Resto dinámico regular en m⁻¹ para separación angular t [rad]."""
        l = 2*r*np.sin(t/2)
        return np.cos(t)*(np.expm1(1j*K*l)/l if l else 1j*K)
    return MU*r*r*quad(diferencia, 0, np.pi, complex_func=True)[0]
