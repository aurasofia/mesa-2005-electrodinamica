"""Pruebas de la red, independientes de los resultados FEM."""
import unittest
import numpy as np

from sistema_dos_puertos import resolver, s21_ideal, ecuacion_5
from optimizacion import buscar_maximo


class Red(unittest.TestCase):
    """Controles numéricos de la convención RMS y de las figuras 4 y 5."""

    def test_red_y_potencia(self):
        """Comprueba S21 y la potencia saliente para 1 W en la red ideal."""
        x = np.linspace(0, 3, 17)[:, None]
        y = np.linspace(0, 3, 19)
        _, _, b = resolver(-50j*x, -50j*y, -50j*x)
        np.testing.assert_allclose(b[..., 1], ecuacion_5(x, y), atol=3e-15, rtol=0)
        np.testing.assert_allclose(np.sum(abs(b)**2, axis=-1), 1., atol=5e-15, rtol=0)
        self.assertEqual(s21_ideal(1., 0.), 0j)

    def test_recíproca_con_carga(self):
        """Excita en ambos sentidos y mide la pérdida R|I₂|² en W para R=100 Ω."""
        z = (-300j, -125j, 100-250j)
        I, V, b = resolver(*z)
        _, _, c = resolver(*z, a1=0., a2=1.)
        np.testing.assert_allclose(b[1], c[0], rtol=1e-13)
        np.testing.assert_allclose((V+50*I)/(2*np.sqrt(50)), [1, 0], atol=1e-14)
        self.assertAlmostEqual(1-np.vdot(b, b).real, 100*abs(I[1])**2, places=13)

    def test_mutua_compleja(self):
        """Controla V=ZI y las ondas para una Z compleja simétrica (Ω)."""
        Z = np.array([[12-56j, 2-34j], [2-34j, 14-12j]])
        a = np.array([.4+.3j, -.3j])
        I, V, b = resolver(Z[0, 0], Z[0, 1], Z[1, 1], 75., *a)
        np.testing.assert_allclose(V, Z@I, atol=1e-14)
        np.testing.assert_allclose(V, np.sqrt(75)*(a+b), atol=1e-14)

    def test_optimo(self):
        """Verifica el máximo ideal adimensional, incluso más allá de y=3."""
        for x in [0., .7, 1., 3., 8.]:
            y, s, _, tope = buscar_maximo(x)
            self.assertLess(abs(y-np.hypot(x, 1)), 2e-7)
            self.assertAlmostEqual(s, 1., places=12)
            self.assertLess(y, tope)
            if x >= 3:
                self.assertGreater(y, 3.)


if __name__ == "__main__":
    unittest.main()
