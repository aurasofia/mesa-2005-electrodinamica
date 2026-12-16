"""Pruebas 3D de la espira, los perfiles y las métricas, sin leer salidas."""
import unittest

import numpy as np
from numpy.testing import assert_allclose, assert_array_equal

import reconstruir as rc
import resolucion as rs


class Campos(unittest.TestCase):
    """Controles de simetría, fase, orientación y normalización para 1 A."""

    @classmethod
    def setUpClass(cls):
        """Resuelve una única malla reducida de 512 elementos por modo."""
        cls.a = rc.calcular(512, 8, 24)

    def test_mascara_del_conductor(self):
        """El radio del hilo es 0,2 mm. Se conserva la traza del vacío."""
        r = np.array([4.8, 4.9, 5., 5.1, 5.2])
        z = np.array([0., .2])
        hz, hr = rc.anillo(r, z)
        metal = [[False, True, True, True, False], [False]*5]
        for campo in (hz, hr):
            assert_array_equal(np.isnan(campo), metal)
        self.assertGreater(hz[0, 0].real, 0.)
        self.assertLess(hz[0, -1].real, 0.)

    def test_reflexion_axial(self):
        """Bajo z → −z, Hz es par y Hρ impar en el vacío de la espira."""
        hz, hr = rc.anillo(np.array([0., 2., 5., 8.]), np.array([-1.2, 1.2]))
        assert_allclose(hz[0], hz[1], rtol=1e-12)
        assert_allclose(hr[0], -hr[1], rtol=1e-12)
        assert_array_equal(hr[:, 0], 0.)
        self.assertGreater(hr[1, 2].real, 0.)

    def test_plano_fuera_del_eje(self):
        """Verifica Hx, Hy y Hz por Biot y Savart retardado en x=−3, y=4 y z=1,2 mm."""
        r, z = np.arange(0, 8.01, .1), np.array([1.2])
        hz, hr = rc.anillo(r, z)
        d = dict(r=r, z=z)
        # Reutilizar un plano conocido aísla la conversión cilíndrica.
        for k in ('f', 'i', 'v'):
            d['H'+k], d['R'+k] = hz, hr
        for k in ('Sr', 'Sd', 'Sv', 'Sdv'):
            d[k] = np.ones_like(hz)
        plano = rc.plano(d, 0, [-3., 0., 3.], [0., 4.])
        t = np.arange(512)*2*np.pi/512
        pos = rc.R1*np.stack([np.cos(t), np.sin(t), np.zeros_like(t)], axis=1)
        dl = np.stack([-pos[:, 1], pos[:, 0], pos[:, 2]], axis=1)*(2*np.pi/512)
        dr = np.array([-.003, .004, .0012])-pos
        l = np.linalg.norm(dr, axis=1)
        g = (1-1j*rc.K*l)*np.exp(1j*rc.K*l)/(4*np.pi*l**3)
        manual = g @ np.cross(dl, dr)
        assert_allclose([plano[k][1, 0] for k in ('Hxf','Hyf','Hzf')], manual, rtol=1e-9)
        assert_allclose(plano['Hxf'][1, 0], -plano['Hxf'][1, 2])
        assert_allclose(plano['Hyf'][1, 0], plano['Hyf'][1, 2])
        self.assertEqual(plano['Hxf'][0, 1], 0j)

    def test_vacio_hankel(self):
        """Contrasta las transformadas J₀ y J₁ con la integral de corriente."""
        r, z = np.array([0., 2.4, 5., 7.1, 11.]), np.array([6.4, 8., 11.2])
        hz, hr = rc.anillo(r, z)
        assert_allclose(self.a.evaluar(z/1000, r/1000, libre=True), hz, atol=1e-8, rtol=0)
        assert_allclose(rc.transversal(self.a, r/1000, z/1000, True), hr, atol=1e-8, rtol=0)

    def test_divergencia_con_lente(self):
        """El campo de salida satisface ∂ρ(ρHρ)/ρ + ∂zHz = 0 fuera del eje."""
        r, z, h = .0024, .0079, 1.e-7
        dr = np.array([-h, h])
        radial = rc.transversal(self.a, r+dr, z)[0]
        axial = self.a.evaluar(z+dr, r)[:, 0]
        div_r = np.diff((r+dr)*radial)/(2*h*r)
        div_z = np.diff(axial)/(2*h)
        assert_allclose(div_r, -div_z, rtol=1e-6)

    def test_receptor_desplazado_en_vacio(self):
        """Contrasta M [H] con la integral de Neumann en x=3, y=4 y z=8 mm."""
        t = np.arange(96)*2*np.pi/96
        espira = rc.R1*np.stack([np.cos(t), np.sin(t), np.zeros_like(t)], axis=1)
        delta = espira[:, None, :]-espira[None, :, :]+np.array([.003,.004,.008])
        l = np.linalg.norm(delta, axis=2)
        tangentes = np.cos(t[:, None]-t[None, :])
        neumann = np.pi*rc.MU*rc.R1**2*np.mean(tangentes*np.exp(1j*rc.K*l)/l)
        m = self.a.evaluar(.008, .005, r2=rc.R2, libre=True).item()
        assert_allclose(m, neumann, rtol=1e-8, atol=0.)

    def test_pico_y_ausencia_de_pico(self):
        """El control en vacío tiene máximo de borde. La lente adapta en el interior."""
        r, z = np.arange(151)*.04, np.arange(-40,81)*.04
        mutua = self.a.evaluar((8+z)/1000, r/1000, r2=rc.R2)
        s = abs(rc.red(mutua.real)[0])
        fino = rs._cortes(z, r, s, 'Sr', 1)[0]
        grueso = rs._cortes(z, r, s, 'Sr', 2)[0]
        self.assertAlmostEqual(fino['Z']['pico_mm'], -.1705, delta=.003)
        for corte in ('Z', 'XY_pico'):
            self.assertAlmostEqual(fino[corte]['fwhm_mm'], grueso[corte]['fwhm_mm'],
                                   delta=.005)
        libre = self.a.evaluar((8+z)/1000, r/1000, r2=rc.R2, libre=True)
        control = rs._cortes(z, r, abs(rc.red(libre.real)[0]), 'Sv', 1)[0]
        self.assertIsNone(control['Z']['fwhm_mm'])
        self.assertNotIn('XY_pico', control)


class Anchuras(unittest.TestCase):
    """Perfiles sintéticos de referencia para comprobar la medición en mm."""

    def test_amplitud_y_potencia(self):
        """Para una gaussiana, la FWHM de amplitud es √2 veces la de potencia."""
        x = np.linspace(-3., 3., 301)
        a = rs._medir(x, np.exp(-(x-.137)**2), False, True)
        self.assertAlmostEqual(a['pico_mm'], .137, delta=2e-6)
        self.assertAlmostEqual(a['fwhm_mm'], 2*np.sqrt(np.log(2)), delta=1e-6)
        self.assertAlmostEqual(a['fwhm_potencia_mm'], np.sqrt(2*np.log(2)), delta=1e-6)

    def test_anillo_y_lobulo_central(self):
        """Un anillo a 3 mm y un lóbulo central admiten medidas distintas."""
        r = np.linspace(0., 6., 301)
        a = rs._medir(r, np.exp(-4*r**2)+2*np.exp(-4*(r-3)**2), True, False)
        self.assertIsNone(a['fwhm_mm'])
        self.assertAlmostEqual(a['separacion_crestas_mm'], 6., delta=1e-6)
        self.assertAlmostEqual(a['fwhm_central_mm'], np.sqrt(np.log(2)), delta=1e-5)

    def test_ventana_o_hilo(self):
        """Una ventana incompleta y el borde del metal impiden asignar anchura."""
        x = np.arange(-10, 11)/10
        self.assertIsNone(rs._medir(x, np.exp(-x*x/4), False, False)['fwhm_mm'])
        r = np.arange(601)/100
        h = abs(rc.anillo(r, np.array([0.]))[0][0])
        a = rs._medir(r, h, True, False)
        self.assertIsNone(a['fwhm_mm'])
        self.assertIn('hilo', a['estado'])


if __name__ == '__main__':
    unittest.main()
