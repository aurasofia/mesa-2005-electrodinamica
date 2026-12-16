"""Transferencia evanescente del campo directo entre z=0⁺ y z=2d.

Para un modo q>k0, s=d sqrt(q²-k0²). La espira aislada emite en 0⁺ un
espectro C(q)=i q² I D1(q)/(2 p0). En 2d, Hz con lente es C T exp(−s)
y en vacío C exp(−2s). Se cancela C simbólicamente para extender la
transferencia por continuidad allí donde D1=0. No se divide entre muestras
del campo ni se incluye la reflexión sobre la fuente en el denominador.
La respuesta de una espira finita y la de una fuente puntual son distintas.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent/'nucleo'))
from parametros import K, D, E, M
from fem_espectral import resolver_modo, espectro

PERDIDA = E.imag
Q5 = 2*np.pi/.005  # rad/m, periodo espacial transversal de 5 mm
S5 = D*np.sqrt((Q5-K)*(Q5+K))


def _modal(s, n, delta):
    """Factor complejo FEM para s>0, n elementos y e=m=−1+iδ.

    Se incluyen los dos trayectos exteriores entre fuente y plano imagen.
    s, delta y la respuesta del campo son adimensionales. q va en rad/m.
    """
    q = np.hypot(K, s/D)
    material = -1 + 1j*delta
    u = resolver_modo(q, n, material, material)[0]
    return u[-1]*np.exp(-s)


def _malla(a):
    """Reconoce el N del espectro Modos de las corridas normal y rápida.

    Modos no almacena N. En lugar de inferirlo del orden de cuadratura,
    se contrasta una traza evanescente de control con ambas mallas.
    """
    j = np.argmin(abs(a.p.imag*D-7.5))
    for n in (4096, 1024):
        valor = resolver_modo(a.q[j], n)[0][-1]
        if np.isclose(valor, a.T[j], rtol=1e-9, atol=1e-11):
            return n
    raise ValueError('El diagnóstico espera las trazas de la corrida normal o rápida.')


def _raiz(s, ganancia, n, delta, alto):
    """Cruce FEM de media amplitud en s. Alto elige la rama descendente.

    La malla espectral inicial acota el cruce. Se refina mediante Brent
    resolviendo el sistema P1 para cada s, sin interpolar las amplitudes.
    """
    signo = abs(ganancia) >= .5
    indices = np.flatnonzero((signo[:-1] == alto) & (signo[1:] != alto))
    if not len(indices):
        raise ArithmeticError('La malla no encierra el cruce evanescente.')
    i = indices[-1 if alto else 0]
    # La raíz se puede mover entre mallas. Ampliar el intervalo si hace falta.
    f = lambda v: abs(_modal(v, n, delta))-.5
    j = i+1
    while i > 0 and (f(s[i]) >= 0) != alto:
        i -= 1
    while j < len(s)-1 and (f(s[j]) >= 0) == alto:
        j += 1
    return brentq(f, s[i], s[j], xtol=1e-12)


def _fila(tipo, n, delta, s, valor):
    """Fila de la tabla. Factor complejo sin unidades, q en rad/m, longitudes en mm."""
    q = np.hypot(K, s/D)
    return dict(tipo=tipo, n=n, perdida=delta, s=s, q_rad_m=q, q_sobre_k0=q/K,
                periodo_mm=2000*np.pi/q, semiperiodo_mm=1000*np.pi/q,
                factor_re=valor.real, factor_im=valor.imag, amplitud_lente=abs(valor),
                amplitud_vacio=np.exp(-2*s))


def diagnostico(a, destino):
    """Compara transmisión TE evanescente, control y sensibilidad a pérdidas.

    a es el espectro de calcular(4096,12,24) o calcular(1024,6,24).
    destino es la carpeta datos/. Escribe el CSV y la figura 08, y devuelve
    escalares para JSON. La mitad de amplitud es un umbral descriptivo,
    independiente de la frecuencia espacial máxima de la cuadratura.
    """
    if E != M or E.real != -1 or PERDIDA <= 0:
        raise ValueError('Esta prueba se definió para e=m=−1+iδ con δ positiva.')
    destino = Path(destino)
    n = _malla(a)
    usar = a.q > K
    q = a.q[usar]
    s = a.p.imag[usar]*D
    filas = []
    curvas = {PERDIDA: a.T[usar]*np.exp(-s)}
    # Sensibilidad de la misma lente al cambiar solo la pérdida de ambos
    # parámetros. Las corridas auxiliares no sustituyen al cálculo nominal.
    for delta in (PERDIDA/2, PERDIDA*2):
        mat = -1 + 1j*delta
        curvas[delta] = espectro(q, n, mat, mat)[0]*np.exp(-s)
    # Resolver muestras adicionales en s, por la pendiente en incidencia
    # casi rasante. Son solo para diagnóstico, no pesos de cuadratura.
    s_zoom = np.geomspace(1.2e-6, .004, 120)
    q_zoom = np.hypot(K, s_zoom/D)
    mezcla = np.r_[s, s_zoom]
    indices = np.argsort(mezcla)
    s = mezcla[indices]
    q = np.r_[q, q_zoom][indices]
    for delta in curvas:
        mat = -1 + 1j*delta
        zoom = espectro(q_zoom, n, mat, mat)[0]*np.exp(-s_zoom)
        curvas[delta] = np.r_[curvas[delta], zoom][indices]
    g = curvas[PERDIDA]
    for delta, valores in curvas.items():
        filas.extend(_fila('muestra', n, delta, si, vi) for si, vi in zip(s, valores))
    mallas = [512, 1024, 2048, 4096, 8192]
    cruces = {}
    for nivel in mallas:
        sh = _raiz(s, g, nivel, PERDIDA, True)
        fila = _fila('cruce_alto', nivel, PERDIDA, sh, _modal(sh, nivel, PERDIDA))
        cruces[nivel] = fila
        filas.append(fila)
    nominal = cruces[n]
    bajo = _raiz(s, g, n, PERDIDA, False)
    rasante = _fila('cruce_rasante', n, PERDIDA, bajo, _modal(bajo, n, PERDIDA))
    prueba = _fila('periodo_5mm', n, PERDIDA, S5, _modal(S5, n, PERDIDA))
    filas.extend((rasante, prueba))
    extra = {}
    for delta, nombre in ((PERDIDA/2, 'mitad'), (PERDIDA*2, 'doble')):
        x = _raiz(s, curvas[delta], n, delta, True)
        fila = _fila('cruce_alto', n, delta, x, _modal(x, n, delta))
        extra['periodo_perdida_'+nombre+'_mm'] = fila['periodo_mm']
        filas.append(fila)
    if max(abs(f['amplitud_lente']-.5) for f in cruces.values()) > 1e-7:
        raise ArithmeticError('El cruce descendente no se resolvió con precisión suficiente.')
    with (destino/'espectro_util.csv').open('w', encoding='utf-8', newline='') as archivo:
        tabla = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        tabla.writeheader()
        tabla.writerows(filas)
    _dibujar(destino.parent/'figuras', s, q, curvas, nominal, rasante, prueba)
    salida = dict(s_alto=nominal['s'], q_alto_rad_m=nominal['q_rad_m'],
                  q_alto_sobre_k0=nominal['q_sobre_k0'], periodo_mm=nominal['periodo_mm'],
                  semiperiodo_mm=nominal['semiperiodo_mm'], s_rasante=bajo,
                  q_rasante_menos_k0_rad_m=rasante['q_rad_m']-K, q_5mm_rad_m=Q5,
                  lente_5mm=prueba['amplitud_lente'], vacio_5mm=prueba['amplitud_vacio'],
                  cambio_4096_8192_rad_m=abs(cruces[4096]['q_rad_m']-cruces[8192]['q_rad_m']),
                  **extra)
    return dict(n=n, **{k: float(v) for k, v in salida.items()})


def _dibujar(carpeta, s, q, curvas, alto, bajo, prueba):
    """Representa datos FEM y vacío a 2d. q en rad/m y s adimensional.

    La zona rasante se separa en escala logarítmica de s para distinguir
    el cruce bajo del que describe la pérdida de detalles transversales.
    """
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter
    tinta, mar, cobre, morado = '#122e46', '#006f73', '#b84620', '#805084'
    fmt = lambda v, dec: f'{v:.{dec}f}'.replace('.', ',')
    with plt.rc_context({'font.family':'DejaVu Sans', 'font.size':11, 'pdf.fonttype':42,
                         'axes.spines.top':False, 'axes.spines.right':False,
                         'axes.edgecolor':'#718c9e','axes.labelcolor':tinta, 'text.color':tinta,
                         'xtick.color':tinta, 'ytick.color':tinta, 'axes.axisbelow':True}):
        fig, axes = plt.subplots(1, 2, figsize=(13.3, 6.6), gridspec_kw={'width_ratios':[1.66,1]})
        fig.subplots_adjust(left=.075, right=.975, bottom=.272, top=.741, wspace=.17)
        fig.text(.045, .925, 'Transferencia del campo evanescente en el plano imagen',
                 size=19, weight='bold')
        fig.text(.045, .868, '3 GHz   /   De la espira aislada en z = 0⁺ a z = 8 mm   /   '
                 'Variación de las pérdidas en εᵣ = μᵣ = −1 + iδ', color='#496778', size=12)
        for j, ax in enumerate(axes):
            coord = q if j == 0 else s
            ax.grid(axis='y', color='#d8e4ea', lw=.7)
            ax.axhline(.5, color='#6d8394', lw=1.0, ls=':')
            ax.plot(coord, np.exp(-2*s), ls='--', lw=1.8, color=cobre, label='Vacío')
            for factor, color, estilo, grosor in ((.5,morado,':',2.1), (2,tinta,'-.',1.9), (1,mar,'-',2.6)):
                delta = factor*PERDIDA
                ax.plot(coord, abs(curvas[delta]), ls=estilo, lw=grosor, color=color,
                        label='δ = '+fmt(delta,4).rstrip('0'))
            ax.set_ylim(-.03,1.09)
            ax.set_yticks([0,.25,.5,.75,1])
            ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f'{x:g}'.replace('.',',')))
            ax.tick_params(labelsize=10)
        a, b = axes
        a.set_title('Cruce descendente al 50 % de amplitud', color=tinta,
                    loc='left', fontsize=13, pad=13, weight='bold')
        a.set(xlabel=r'Número de onda transversal  $q$  (rad/m)',
              ylabel=r'Amplitud relativa  $|H_z(2d)/H_{z,\mathrm{directo}}(0^+)|$',
              xlim=(K,3100), xticks=[K,500,1000,1500,2000,2500,3000])
        a.set_xticklabels([r'$k_0$', '500', '1000', '1500', '2000', '2500', '3000'])
        a.legend(loc='upper right', frameon=False, fontsize=10.0)
        a.scatter([alto['q_rad_m'],Q5], [.5, prueba['amplitud_lente']], s=48, color=mar,
                  edgecolor='white', linewidth=1.1, zorder=6)
        a.annotate('Periodo de 5 mm\nCon lente  '+fmt(prueba['amplitud_lente'],4)+
                   '\nEn vacío  '+fmt(prueba['amplitud_vacio']*1e5,2)+' × 10⁻⁵', xy=(Q5,prueba['amplitud_lente']),
                   xytext=(515,.655), fontsize=10.5,
                   arrowprops=dict(arrowstyle='-', lw=1, color=mar))
        a.annotate('q = '+fmt(alto['q_rad_m'],1)+' rad/m\nPeriodo de '+fmt(alto['periodo_mm'],3)+' mm',
                   xy=(alto['q_rad_m'],.5), xytext=(945,.247), color=mar, weight='bold',
                   fontsize=10.5, arrowprops=dict(arrowstyle='-', color=mar, lw=1))
        b.set_title('Detalle cerca de la incidencia rasante', color=tinta,
                    loc='left', fontsize=13, pad=13, weight='bold')
        b.set(xscale='log', xlim=(1.2e-6, .004), xlabel=r'Atenuación adimensional  $s=d\sqrt{q^2-k_0^2}$')
        b.scatter([bajo['s']], [.5], s=48, color=mar, edgecolor='white', linewidth=1.1, zorder=6)
        b.annotate('Cruce ascendente\ns ≈ '+fmt(bajo['s']*1e5,2)+' × 10⁻⁵',
                   xy=(bajo['s'],.5), xytext=(.00013,.22), color=mar, weight='bold', fontsize=10.5,
                   arrowprops=dict(arrowstyle='-', color=mar, lw=1))
        fig.text(.045,.142, f'Galerkin con {alto["n"]} elementos. El factor de campo es |T| exp(−s) con lente y exp(−2s) en vacío. '
                 'La curva verde usa δ = 0,001.', fontsize=10.6)
        fig.text(.045,.096,'Al aumentar las pérdidas, el cruce alto se desplaza hacia periodos más largos. '
                 'El periodo y su mitad caracterizan este umbral modal.', fontsize=10.6)
        fig.text(.045,.050,'Para inferir resolución entre dos fuentes se necesitaría estudiar su respuesta conjunta. '
                 'El ancho de |S₂₁| mide la localización con un receptor concreto.', fontsize=10.6)
        carpeta.mkdir(parents=True,exist_ok=True)
        for ext in ('png','pdf'):
            fig.savefig(carpeta/('08_espectro.'+ext),dpi=320,facecolor='white')
        plt.close(fig)
