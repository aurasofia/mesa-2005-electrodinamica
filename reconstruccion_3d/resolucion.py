"""Medidas de perfiles en la reconstrucción axisimétrica de Mesa.

Todas las coordenadas de entrada y salida están en mm. Se interpola el módulo
lineal de la señal. La anchura de amplitud usa el nivel 1/2, y la de potencia
usa 1/√2 de la amplitud. Para un campo sin detector no se infiere potencia.
"""
import csv
import numpy as np
from scipy.constants import c
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

MEDIA_LAMBDA = 1e3*c/(2*3e9)
CASOS = ('Hf', 'Hi', 'Hv', 'Sr', 'Sd', 'Sv', 'Sdv')


def _flancos(x, y, curva, centro, nivel):
    """Cruces más próximos al máximo [mm] en un tramo de amplitud continua.

    x e y son las muestras del tramo. Se encierra cada raíz al avanzar desde
    el máximo hacia fuera y se refina con Brent en la cúbica del módulo.
    Devuelve dos posiciones y anchura. Una raíz ausente invalida la anchura.
    """
    extremos = []
    for lado in (-1, 1):
        candidatos = x[((x-centro)*lado > 0) & (y <= nivel)]
        if not len(candidatos):
            extremos.append(None)
            continue
        fin = candidatos[-1] if lado < 0 else candidatos[0]
        lo, hi = sorted((centro, fin))
        extremos.append(float(brentq(lambda t: curva(t)-nivel, lo, hi)))
    a, b = extremos
    return a, b, None if a is None or b is None else b-a


def _medir(x, y, radial, puerto):
    """Analiza un corte axial o radial de amplitud [A/m o adimensional].

    Para el radio se refleja el perfil por simetría. El máximo se refina
    buscando una derivada nula en torno al mayor nodo. Los huecos del hilo
    separan tramos. Una cresta anular se describe por su radio y diámetro,
    nunca por un supuesto diámetro de un único foco en el origen.
    """
    if radial:
        x, y = np.r_[-x[:0:-1], x], np.r_[y[:0:-1], y]
    registro = dict(estado='', pico_mm=None, pico=None, izquierdo_mm=None,
                     derecho_mm=None, fwhm_mm=None, fwhm_potencia_mm=None,
                     fwhm_central_mm=None, separacion_crestas_mm=None,
                     fwhm_sobre_media_lambda=None)
    validos = np.isfinite(y)
    j = np.argmax(np.where(validos & ((x >= 0) if radial else True), y, -np.inf))
    if not validos[j] or y[j] <= 0:
        registro['estado'] = 'Sin señal medible'
        return registro
    registro.update(pico_mm=float(x[j]), pico=float(y[j]))
    if j == 0 or j == len(y)-1:
        registro['estado'] = 'Máximo en el borde de la ventana'
        return registro
    if not (validos[j-1] and validos[j+1]):
        registro['estado'] = 'Máximo muestreado junto al hilo excluido'
        return registro
    if y[j-1] == y[j] == y[j+1]:
        registro['estado'] = 'Meseta sin máximo aislado'
        return registro

    # Un interpolante no puede cruzar la región enmascarada.
    a = np.flatnonzero(~validos[:j])
    b = np.flatnonzero(~validos[j:])
    i0, i1 = (a[-1]+1 if len(a) else 0), (j+b[0] if len(b) else len(x))
    x, y, j = x[i0:i1], y[i0:i1], j-i0
    curva = CubicSpline(x, y)
    pendiente = curva.derivative()
    centro = float(x[j])
    if not (radial and centro == 0):
        if pendiente(x[j-1]) > 0 and pendiente(x[j+1]) < 0:
            centro = float(brentq(pendiente, x[j-1], x[j+1]))
    altura = float(curva(centro))
    registro.update(pico_mm=centro, pico=altura)
    if radial and centro > 0:
        registro.update(estado='Cresta anular dominante',
                        separacion_crestas_mm=2*centro)
        # Solo medir el lóbulo central si desciende por debajo de su propia
        # media altura antes de llegar al anillo. No mezclar ambos lóbulos.
        k = np.argmin(abs(x))
        if x[k] == 0 and y[k] > y[k+1] and min(y[k:j+1]) < y[k]/2:
            registro['fwhm_central_mm'] = _flancos(x, y, curva, 0., y[k]/2)[2]
        return registro
    izq, der, ancho = _flancos(x, y, curva, centro, altura/2)
    registro.update(izquierdo_mm=izq, derecho_mm=der, fwhm_mm=ancho,
                    estado='Máximo interior' if ancho is not None
                    else 'Máximo interior sin dos cruces en la ventana')
    if ancho is not None:
        registro['fwhm_sobre_media_lambda'] = ancho/MEDIA_LAMBDA
        if radial:
            registro['fwhm_central_mm'] = ancho
    if puerto:
        registro['fwhm_potencia_mm'] = _flancos(x, y, curva, centro, altura/np.sqrt(2))[2]
    return registro


def _fuente_extendida(paso):
    """Hz exacto sobre el eje para I=1 A y r₁=5 mm, sin lente, a 3 GHz.

    La ventana ±10 mm permite ver los dos cruces axiales de la espira.
    l es la distancia al alambre [m]. Devuelve z local [mm] y |Hz| [A/m].
    Esta referencia auxiliar está separada de los datos de la reconstrucción.
    """
    z = np.linspace(-10., 10., 2*round(10/paso)+1)
    radio, k = .005, 2*np.pi*3e9/c
    l = np.hypot(radio, z*1e-3)
    return z, radio**2*np.sqrt(1+(k*l)**2)/(2*l**3)


def _cortes(z, r, amplitud, caso, factor):
    """Submuestrea el campo y devuelve métricas y perfiles [mm] para un caso.

    Se conserva el origen. Los planos fijos son los nodos más cercanos a 0 y
    1,2 mm. El plano del máximo axial interior de un puerto se obtiene por
    interpolación cúbica en zeta de cada columna de amplitudes.
    """
    i0 = np.argmin(abs(z))
    iz = np.unique(np.r_[0, np.arange(i0 % factor, len(z), factor), len(z)-1])
    axial, radio = z[iz], r[::factor]
    puerto = caso.startswith('S')
    perfiles = {'Z': (axial, amplitud[iz, 0], None)}
    eje = _medir(axial, amplitud[iz, 0], False, puerto)
    if caso == 'Hf':
        perfiles['Z_ext'] = (*_fuente_extendida(float(np.median(np.diff(z)))*factor), None)
    for clave, altura in [('XY_0', 0.), ('XY_1p2', 1.2)]:
        j = np.argmin(abs(z-altura))
        perfiles[clave] = (radio, amplitud[j, ::factor], float(z[j]))
    if puerto and eje['estado'].startswith('Máximo interior'):
        zeta = eje['pico_mm']
        plano = CubicSpline(axial, amplitud[iz, ::factor], axis=0)(zeta)
        perfiles['XY_pico'] = (radio, plano, zeta)
    medidas = {}
    for clave, (x, h, plano) in perfiles.items():
        radial = clave.startswith('XY')
        m = eje if clave == 'Z' else _medir(x, h, radial, puerto)
        m['paso_mm'] = float(np.median(np.diff(x)))
        m['plano_zeta_mm'] = plano
        m['plano_z_mm'] = None if plano is None else plano+(0. if caso == 'Hf' else 8.)
        m['desplazamiento_mm'] = (m['pico_mm'] if not radial and caso != 'Hf'
                                  and m['estado'].startswith('Máximo interior') else None)
        medidas[clave] = m
    return medidas, perfiles


def _tabla_perfiles(archivo, caso, perfiles):
    """Exporta cortes diametrales X e Y y axiales Z en mm, sin pasar a dB."""
    for nombre, (x, h, plano) in perfiles.items():
        radial = nombre.startswith('XY')
        if radial:
            x, h = np.r_[-x[:0:-1], x], np.r_[h[:0:-1], h]
        for eje in ('X', 'Y') if radial else ('Z',):
            archivo.writerows((caso, nombre, eje, plano, u,
                               valor if np.isfinite(valor) else None,
                               valor**2 if caso.startswith('S') else None)
                              for u, valor in zip(x, h))


def analizar(d, destino):
    """Calcula anchuras en mm y su sensibilidad al paso de observación.

    d contiene r y zeta (clave z) en mm y matrices complejas (nz,nr) de
    Hz en A/m y S21 adimensional. destino es la carpeta de datos (Path).
    Devuelve un diccionario serializable en JSON. Un None indica medida
    inexistente o no aplicable. El cambio absoluto al duplicar el paso
    estima sensibilidad de muestreo, sin cuantificar el error de Maxwell,
    de la cuadratura espectral ni del modelo físico.
    """
    r, z = np.asarray(d['r']), np.asarray(d['z'])
    if not (np.all(np.diff(r) > 0) and np.all(np.diff(z) > 0) and np.isclose(r[0], 0)):
        raise ValueError('Se requiere r creciente desde cero y zeta creciente.')
    resumen = dict(media_lambda_mm=MEDIA_LAMBDA,
                   criterio='Módulo a media altura. Potencia solo para los puertos.',
                   muestreo='Diferencia absoluta de anchuras entre los pasos h y 2h.',
                   cresta_Sr='El máximo axial de Sr pertenece a una cresta de adaptación. '
                             'El máximo tridimensional de Sr no es único.')
    with (destino/'perfiles.csv').open('w', newline='', encoding='utf-8') as p, \
         (destino/'anchos.csv').open('w', newline='', encoding='utf-8') as a, \
         (destino/'convergencia_anchos.csv').open('w', newline='', encoding='utf-8') as g:
        perfiles, anchos, convergencia = csv.writer(p), csv.writer(a), csv.writer(g)
        perfiles.writerow(['caso','corte','eje','plano_zeta_mm','coordenada_local_mm',
                           'Hz_A_m_o_S21_modulo','S21_modulo_cuadrado'])
        convergencia.writerow(['caso','corte','factor','paso_mm','estado','pico_mm',
                               'fwhm_mm','dif_fwhm_vs_h_mm','fwhm_central_mm',
                               'fwhm_potencia_mm','separacion_crestas_mm'])
        cabecera = True
        for caso in CASOS:
            amplitud = abs(d[caso])
            if amplitud.shape != (len(z),len(r)):
                raise ValueError(f'{caso} debe tener la forma (nz,nr).')
            corridas = {}
            for f in (1, 2, 4, 8):
                corridas[f], cortes = _cortes(z, r, amplitud, caso, f)
                if f == 1:
                    _tabla_perfiles(perfiles, caso, cortes)
            resumen[caso] = corridas[1]
            for clave, fino in corridas[1].items():
                for campo, cambio in [('fwhm_mm','delta_muestreo_mm'),
                                      ('fwhm_potencia_mm','delta_potencia_mm'),
                                      ('fwhm_central_mm','delta_central_mm'),
                                      ('pico_mm','delta_pico_mm')]:
                    grueso = corridas[2].get(clave, {}).get(campo)
                    fino[cambio] = (None if fino[campo] is None or grueso is None
                                    else abs(fino[campo]-grueso))
                if cabecera:
                    anchos.writerow(['caso','corte','eje',*fino.keys()])
                    cabecera = False
                for eje in ('X','Y') if clave.startswith('XY') else ('Z',):
                    anchos.writerow([caso,clave,eje,*fino.values()])
                for f in corridas:
                    if clave not in corridas[f]:
                        continue
                    m = corridas[f][clave]
                    dif = (None if m['fwhm_mm'] is None or fino['fwhm_mm'] is None
                           else abs(m['fwhm_mm']-fino['fwhm_mm']))
                    convergencia.writerow([caso,clave,f,m['paso_mm'],m['estado'],m['pico_mm'],
                                           m['fwhm_mm'],dif,m['fwhm_central_mm'],
                                           m['fwhm_potencia_mm'],m['separacion_crestas_mm']])
    return resumen
