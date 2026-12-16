"""Convergencia de Hz, M y la localización espacial por |S21| a 3 GHz.

La respuesta de las espiras admite simetría cilíndrica. Se refina una
variable de la simulación por vez, manteniendo independientes los cruces
de media amplitud del tamaño de píxel o del vóxel de visualización.
"""
import csv
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent / 'nucleo'))
from parametros import D, DELTA, SALIDA, R2, E, M, K
from espectro_angular import calcular, nodos, Modos
from green_referencia import factores, transferencia
from simulaciones import eje, pico, red
from datos import relativo

MODELOS = ('reactivo', 'dinamico')
RADIOS = np.linspace(0., .015, 31)  # 0 a 15 mm, cada 0,5 mm
ALTURAS = D*np.linspace(1.6, 2.8, 16)
METRICAS = ('pico_z_mm', 'FWHM_x_mm', 'FWHM_z_mm')


def _exacta(orden, corte):
    """Devuelve Modos de referencia con T y reflexión B analíticas, sin FEM.

    orden de Gauss y corte s=d Im(p0) adimensionales. La reflexión TE de
    la placa simétrica es r(1-f²)/(1-r² f²), r=(m p0-p)/(m p0+p),
    f=exp(i p d). Se factoriza (m p0)²-p² para evitar cancelaciones.
    El convenio de transmisión es el de Maxwell de green_referencia.py.
    """
    q, p0, w = nodos(orden, corte)
    _, p, _, den = factores(q)
    numerador = K*K*M*(M-E) + q*q*(1-M)*(1+M)
    B = -numerador*np.expm1(2j*p*D)/den
    return Modos(q, p0, w, transferencia(q), B)


def _recortar(modos, corte):
    """Retiene paneles enteros hasta s=corte, sin cambiar sus pesos.

    Se aplica a trazas FEM de Modos, con corte adimensional en un borde
    de panel. Evita resolver varias veces un mismo número de onda.
    """
    seleccionar = modos.p.imag*D < corte
    return Modos(*(v[seleccionar] for v in
                   (modos.q, modos.p, modos.w, modos.T, modos.B)))


def _perfil(modos, modelo, t, rho):
    """|S21| a z=t*d y radio lateral rho [m], R=0. Devuelve un vector.

    Emplea reactancias reales o la versión dinámica con reacción propia
    en ambas diagonales. La mutua compleja integra todo el receptor.
    """
    mutua = modos.evaluar(t*D, rho, r2=R2)[0]
    if modelo == 'reactivo':
        return abs(red(mutua.real)[0])
    l1 = modos.propia(DELTA)[0]
    l2 = modos.propia(t*D-SALIDA)[0]
    return abs(red(mutua, 0, l1, l2)[0])


def _cruce(amplitud, puntos, nivel):
    """Primer cruce desde el máximo hasta el extremo de un perfil.

    amplitud acepta una coordenada escalar o vector y retorna |S21|.
    puntos son mm ordenados desde el máximo, nivel es la mitad de su
    amplitud. Se acota por muestras y se refina en mm con Brent.
    """
    cruces = np.flatnonzero(amplitud(puntos) <= nivel)
    if not len(cruces) or cruces[0] == 0:
        raise ArithmeticError('El intervalo no encierra el cruce de media amplitud.')
    i = cruces[0]
    a, b = sorted(puntos[i-1:i+1])
    return brentq(lambda x: float(amplitud(x)[0]) - nivel, a, b, xtol=1e-11)


def _medir(modos, modelo):
    """Posición y anchuras continuas [mm] de |S21| para Modos y modelo.

    Se busca el máximo axial entre 1,6d y 2,8d. Una derivada centrada de
    cuarto orden de |S21|² mejora la resolución cerca de la cima plana.
    Se mide el intervalo conexo al 50 % en amplitud, equivalente a
    −6,0206 dB relativos. Por simetría XY ambos anchos son iguales.
    """
    t, _, borde = pico(modos, modelo=modelo)
    if borde:
        raise ArithmeticError('Máximo axial en el borde. FWHM incompleta.')

    def pendiente(v):
        """Derivada adimensional de |S21|² en t=v por cinco puntos."""
        h = 1e-4
        amp = abs(eje(modos, v+h*np.array([-2., -1., 1., 2.]), modelo=modelo))
        return ((amp[0]**2-amp[3]**2) + 8*(amp[2]**2-amp[1]**2))/(12*h)

    t = brentq(pendiente, t-.0025, t+.0025, xtol=1e-13)
    z = t*D*1000
    axial = lambda mm: abs(eje(modos, mm/(1000*D), modelo=modelo))
    lateral = lambda mm: _perfil(modos, modelo, t, mm*1e-3)
    altura = float(axial(z)[0])
    izq = _cruce(axial, np.linspace(z, 1.6*D*1000, 121), altura/2)
    der = _cruce(axial, np.linspace(z, 2.8*D*1000, 241), altura/2)
    radio = _cruce(lateral, np.linspace(0, 15, 301), altura/2)
    return dict(pico_z_mm=z, desplazamiento_2d_mm=z-2000*D, pico_abs_S21=altura,
                radio_mitad_mm=radio, z_inferior_mm=izq, z_superior_mm=der,
                FWHM_x_mm=2*radio, FWHM_y_mm=2*radio, FWHM_z_mm=der-izq)


def _evaluar(modos, modelo):
    """Devuelve medidas y los campos complejos Hz [A/m] y M [H].

    Control en 16 alturas y 31 radios del volumen. Se mantiene I=1 A
    en la espira emisora al obtener ambos campos antes de resolver la red.
    """
    return (_medir(modos, modelo), modos.evaluar(ALTURAS, RADIOS),
            modos.evaluar(ALTURAS, RADIOS, r2=R2))


def _errores(res, referencia, prefijo):
    """Errores de norma infinita compleja y diferencias absolutas en mm.

    res y referencia provienen de _evaluar. Se normaliza cada observable
    por su máximo global de referencia para no dividir por nodos del campo.
    """
    obs, h, m = res
    ref, hr, mr = referencia
    err = {prefijo+'Hz': relativo(h, hr), prefijo+'M': relativo(m, mr)}
    for clave in METRICAS:
        err[prefijo+clave] = abs(obs[clave]-ref[clave])
    err[prefijo+'geometria_mm'] = max(err[prefijo+k] for k in METRICAS)
    return err


def estudiar(destino, rapido=False):
    """Guarda convergencia.csv y la figura 06. Devuelve métricas escalares.

    destino es la carpeta datos/ (Path). El modo rápido reduce N y el
    orden. N se contrasta con trazas analíticas a cuadratura idéntica.
    Los controles de orden y corte usan FEM con la otra variable fija.
    Además se registra el error total respecto a la referencia analítica
    con 24 puntos por panel y s máximo 100, para todas las filas.
    """
    destino = Path(destino)
    n0, o0 = (1024, 6) if rapido else (4096, 12)
    mallas = [128, 256, 512, 1024, 2048] if rapido else [256, 512, 1024, 2048, 4096, 8192]
    ordenes = [2, 4, 6, 8, 12] if rapido else [2, 4, 6, 8, 12, 16, 24]
    cortes = [6, 8, 12, 16, 24, 40, 60, 80] if rapido else [6, 8, 10, 12, 16, 20, 24, 32, 40, 60, 80]
    analitica = _exacta(24, 100)
    resumen = dict(radios=len(RADIOS), alturas=len(ALTURAS), orden_referencia=24,
                   corte_referencia=100, n_reactivo=n0, n_dinamico=2*n0, orden=o0)
    filas = []

    for modelo, n, s in (('reactivo', n0, 24), ('dinamico', 2*n0, 60)):
        global_ref = _evaluar(analitica, modelo)
        modal_ref = _evaluar(_exacta(o0, s), modelo)
        grande = calcular(n, o0, max(cortes))
        cache = {}
        for serie, niveles in [('N', mallas), ('orden', ordenes), ('corte', cortes)]:
            claves = [(k, o0, s) if serie == 'N' else
                      (n, k, s) if serie == 'orden' else (n, o0, k) for k in niveles]
            for c in claves:
                if c not in cache:
                    modos = (_recortar(grande, c[2]) if c[:2] == (n, o0)
                             else calcular(*c))
                    cache[c] = (_evaluar(modos, modelo), len(modos.q))
            control = modal_ref if serie == 'N' else cache[claves[-1]][0]
            for k, c in zip(niveles, claves):
                res, nq = cache[c]
                fila = dict(serie=serie, nivel=k, modelo=modelo, n=c[0], orden=c[1],
                            corte=c[2], nodos_q=nq, principal=int(c == (n, o0, s)),
                            control='analitico_mismos_nodos' if serie == 'N'
                            else 'FEM_' + serie + '_' + str(niveles[-1]))
                fila.update(res[0])
                fila.update(_errores(res, global_ref, 'err_total_'))
                fila.update(_errores(res, control, 'err_aislado_'))
                filas.append(fila)
                if fila['principal']:
                    if serie == 'N':
                        for clave in (*METRICAS, 'FWHM_y_mm', 'desplazamiento_2d_mm', 'pico_abs_S21'):
                            resumen[modelo+'_'+clave] = float(fila[clave])
                        for clave in ('Hz', 'M', *METRICAS, 'geometria_mm'):
                            resumen[modelo+'_err_total_'+clave] = float(fila['err_total_'+clave])
                    for clave in ('Hz', 'M', 'geometria_mm'):
                        resumen[modelo+'_'+serie+'_err_'+clave] = float(fila['err_aislado_'+clave])
    with (destino/'convergencia.csv').open('w', newline='', encoding='utf-8') as f:
        escritor = csv.DictWriter(f, fieldnames=list(filas[0]))
        escritor.writeheader()
        escritor.writerows(filas)
    _figura(destino.parent/'figuras', filas, ordenes[-1], cortes[-1])
    return resumen


def _figura(carpeta, filas, orden_max, corte_max):
    """Guarda PNG a 320 ppp y PDF vectorial con errores aislados del CSV.

    Arriba se usa la malla del campo principal. Abajo se resume para cada
    red la mayor desviación en mm entre posición y anchuras. Las diferencias
    idénticamente cero no admiten representación logarítmica.
    """
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import LogLocator, NullLocator

    azul, verde, naranja = '#122e46', '#006f73', '#b84620'
    with plt.rc_context({'font.size': 10, 'font.family': 'DejaVu Sans',
                         'axes.spines.top': False, 'axes.spines.right': False,
                         'text.color': azul, 'axes.labelcolor': azul, 'axes.edgecolor': '#9aadb7',
                         'xtick.color': azul, 'ytick.color': azul, 'pdf.fonttype': 42}):
        fig, axs = plt.subplots(2, 3, figsize=(12.6, 8.0))
        fig.subplots_adjust(left=.083, right=.978, top=.808, bottom=.213, hspace=.47, wspace=.26)
        fig.text(.04, .936, 'Convergencia del campo y de la localización',
                 fontsize=20, weight='bold')
        fig.text(.04, .888, 'Lente de 4 mm  ·  3 GHz  ·  Sin carga adicional  ·  Cada columna cambia una sola variable',
                 fontsize=11)
        etiquetas = [('N', 'Elementos de la placa'), ('orden', 'Orden de Gauss por intervalo'),
                     ('corte', r'Corte evanescente  $s_{\max}=d\,\mathrm{Im}(p_0)_{\max}$')]
        for j, (serie, titulo) in enumerate(etiquetas):
            axs[0, j].set_title(titulo, fontsize=11, pad=12, color=azul, weight='bold')
            for i in range(2):
                ax = axs[i, j]
                ax.set_yscale('log')
                ax.grid(axis='y', alpha=.7, color='#cbd7dd', lw=.7)
                ax.set_axisbelow(True)
                ax.yaxis.set_major_locator(LogLocator(numticks=6))
                ax.yaxis.set_minor_locator(NullLocator())
                for k, modelo in enumerate(MODELOS):
                    marca = 'o' if k == 0 else 's'
                    color = verde if k == 0 else naranja
                    mod = modelo if i else 'reactivo'
                    lista = [f for f in filas if f['serie'] == serie and f['modelo'] == mod]
                    clave = 'err_aislado_' + ('geometria_mm' if i else ('Hz', 'M')[k])
                    leyenda = ('Reactiva', 'Dinámica')[k] if i else (r'$H_z$', r'$M$')[k]
                    # El extremo de referencia se omite al comparar FEM con FEM.
                    datos = lista if serie == 'N' else lista[:-1]
                    x = np.array([f['nivel'] for f in datos])
                    y = np.array([f[clave] for f in datos])
                    ax.plot(x, np.where(y > 0, y, np.nan), marker=marca, ms=5, lw=1.7,
                            ls='-' if k == 0 else '--', color=color, label=leyenda)
                if serie != 'orden':
                    ax.set_xscale('log')
                    ax.xaxis.set_minor_locator(NullLocator())
                marcas = x if serie != 'corte' else [6, 8, 12, 16, 24, 40, 60]
                ax.set_xticks(marcas, [str(n) for n in marcas], fontsize=9)
                ax.tick_params(axis='y', labelsize=9)
                if j == 0:
                    ax.set_ylabel('Error relativo global' if i == 0 else 'Mayor desviación (mm)')
                    ax.legend(frameon=False, loc='upper right', fontsize=10)
        fig.text(.041, .13, 'Método', color=verde, weight='bold')
        fig.text(.132, .13, 'Arriba, error complejo máximo normalizado en 496 posiciones del volumen. '
                 'Para N se usa la referencia analítica.', fontsize=9.5)
        fig.text(.132, .103, f'Orden y corte se comparan con FEM de orden {orden_max} o corte {corte_max}, '
                 'respectivamente. Se omiten diferencias nulas en escala logarítmica.', fontsize=9.5)
        fig.text(.041, .060, 'Lectura', color=verde, weight='bold')
        fig.text(.132, .060, 'Abajo, el mayor error absoluto de cuatro medidas (posición axial y anchos X, Y, Z a media amplitud). '
                 'La estabilidad numérica', fontsize=9.5)
        fig.text(.132, .033, 'no mide la incertidumbre física. Los cruces de |S₂₁| se calculan con Brent, '
                 'independientemente de los vóxeles del mapa.', fontsize=9.5)
        carpeta.mkdir(parents=True, exist_ok=True)
        for extension in ['png', 'pdf']:
            fig.savefig(carpeta/f'06_convergencia.{extension}', dpi=320, facecolor='white')
        plt.close(fig)
