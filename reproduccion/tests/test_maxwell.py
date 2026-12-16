"""Controles reproducibles de la reducción TE, los campos y el flujo complejo."""
import unittest

import numpy as np
from numpy.testing import assert_allclose

from parametros import K, E, M, D, MU, R1, R2, DELTA, SALIDA, p0, raiz
from fem_espectral import resolver_modo, espectro, csc
from fdfd_espectral import fdfd
from espectro_angular import Modos, nodos, disco
from green_referencia import transferencia
from inductancias import neumann
from simulaciones import red


class MaxwellTE(unittest.TestCase):
    """Ondas de incidencia unitaria. La transmisión es de cara a cara."""

    def test_ramas(self):
        """En vacío la salida se propaga o decae. La losa pasiva invierte la fase."""
        assert_allclose(p0(np.array([0., K, np.sqrt(2)*K])), [K, 0., 1j*K])
        assert_allclose(raiz(K**2*E*M), K*M)
        self.assertGreater(raiz(K**2*E*M-1900.**2).imag, 0.)

    def test_ejemplo_manual(self):
        """Reproduce los tres valores nodales de la guía con p₀d=i en vacío."""
        u, ab, b = resolver_modo(np.hypot(K, 1/D), 2, 1., 1.)
        assert_allclose(12*csc(ab).toarray(), [[38,-23,0],[-23,52,-23],[0,-23,38]])
        assert_allclose(12*b, [24., 0., 0.])
        assert_allclose(u, [2894/2907, 92/153, 1058/2907], rtol=1.e-13)

    def test_bandas_y_dispersa(self):
        """Contrasta solvers de banda y CSC y mide el residuo complejo."""
        u, ab, b = resolver_modo(500., 128)
        v = resolver_modo(500., 128, disperso=True)[0]
        assert_allclose(u, v, rtol=1.e-9)
        self.assertLess(np.linalg.norm(csc(ab)@u-b, np.inf), 1.e-10)

    def test_incidencia_normal(self):
        """Con εr=μr se adapta la impedancia. T conserva la fase negativa."""
        u = resolver_modo(0., 256)[0]
        assert_allclose(u, np.exp(1j*K*M*D*np.linspace(0, 1, 257)), rtol=5.e-8)

    def test_poynting(self):
        """A q=K/2 contrasta la pérdida de flujo con la disipación volumétrica."""
        n, q = 128, K/2
        u = resolver_modo(q, n)[0]
        # Integrales exactas de |u|² y |du/dz|² de los segmentos lineales.
        iz = D/(3*n)*np.sum(abs(u[:-1])**2 + abs(u[1:])**2 +
                            (u[:-1].conj()*u[1:]).real)
        idz = n/D*np.sum(abs(np.diff(u))**2)
        perdida = (K**2*E.imag*iz + M.imag*(q*q*iz+idz)/abs(M)**2)/p0(q).real
        self.assertGreater(perdida, 0.)
        assert_allclose(1-abs(u[0]-1)**2-abs(u[-1])**2, perdida, rtol=1.e-7)

    def test_orden_cerca_del_pico(self):
        """A q=1900 m⁻¹ comprueba segundo orden en la transmisión compleja."""
        q = 1900.
        ref = transferencia(q)
        for metodo in (lambda n: resolver_modo(q, n)[0], lambda n: fdfd(q, n)):
            errores = [abs(metodo(n)[-1]/ref-1) for n in (256, 512, 1024, 2048)]
            ordenes = np.log2(np.array(errores[:-1])/errores[1:])
            assert_allclose(ordenes, 2., atol=.03, rtol=0.)


class Integrales(unittest.TestCase):
    """Inversión radial para 1 A. Se reutilizan las soluciones de cada q."""

    @classmethod
    def setUpClass(cls):
        """Construye tres espectros FEM, incluido vacío con las mismas caras."""
        q, p, w = nodos(orden=10, corte=18)
        cls.libre = Modos(q, p, w, *espectro(q, 512, 1., 1.))
        cls.lente = Modos(q, p, w, *espectro(q, 512))
        cls.inversa = Modos(q, p, w, *espectro(q, 512, lado=1))

    def test_medida_radial(self):
        """Los pesos de i q dq/(4πp₀) integran la constante sin tocar q=K."""
        self.assertFalse(np.any(self.lente.q == K))
        assert_allclose(4*np.pi*sum(self.lente.w), 18/D + 1j*K, rtol=2.e-13)
        assert_allclose(disco(0., R1), np.pi*R1**2, rtol=1.e-14)

    def test_campo_axial_libre(self):
        """Compara Hz en A/m con el campo retardado de la espira en el eje."""
        z = D*np.array([1.6, 2., 2.8])
        l = np.hypot(z, R1)
        hz = R1**2*(1-1j*K*l)*np.exp(1j*K*l)/(2*l**3)
        assert_allclose(self.libre.evaluar(z)[:, 0], hz, rtol=5.e-7)

    def test_mutua_libre(self):
        """Dos espiras a 8 mm. La integral de línea de Neumann verifica M en H."""
        m = self.libre.evaluar(2*D, r2=R2).item()
        assert_allclose(m, neumann(a=2*D, k=K), rtol=5.e-7)

    def test_disco_descentrado(self):
        """Integra Hz en un disco de 3 mm desplazado 2 mm y compara el flujo."""
        z, x, radio = 2*D, .002, .003
        t, w = np.polynomial.legendre.leggauss(24)
        r, dr = (1+t)*radio/2, w*radio/2
        ang = 2*np.pi*np.arange(48)/48
        rho = np.hypot(x+r[:, None]*np.cos(ang), r[:, None]*np.sin(ang))
        h = self.lente.evaluar(z, rho.ravel()).reshape(rho.shape)
        flujo = 2*np.pi*MU*((r*dr) @ h.mean(axis=1))
        assert_allclose(flujo, self.lente.evaluar(z, x, r2=radio).item(), rtol=1.e-9)

    def test_reciprocidad(self):
        """Intercambia las caras de incidencia, ambos radios y el desplazamiento."""
        ida = self.lente.evaluar(2*D, .002, r=R1, r2=.003)
        vuelta = self.inversa.evaluar(2*D, -.002, r=.003, r2=R1)
        assert_allclose(ida, vuelta, rtol=1.e-9)

    def test_disipacion_de_la_red(self):
        """Con M compleja, las diagonales reactivas solas violan la pasividad."""
        z = 2*D
        m = self.lente.evaluar(z, r2=R2).item()
        self.assertLess(red(m)[3], 0.)
        l1 = self.lente.propia(DELTA)[0]
        l2 = self.lente.propia(z-SALIDA)[0]
        s21, _, s11, minimo = red(m, L1=l1, L2=l2)
        self.assertGreater(minimo, 0.)
        self.assertLess(abs(s11)**2 + abs(s21)**2, 1.)


if __name__ == "__main__":
    unittest.main()
