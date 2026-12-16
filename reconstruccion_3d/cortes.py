"""Cortes cartesianos y perfiles de campos y de transmisión coaxiales.

La cuadrícula de entrada usa milímetros. El primer eje de cada matriz
es ζ y el segundo es ρ. H se expresa en A/m y S21 es adimensional.
La rotación alrededor de z equivale a evaluar cada matriz en ρ=√(x²+y²).
No se vuelve a resolver la lente ni se cambia la normalización de la red.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, NullLocator
import numpy as np


TINTA, MAR, COBRE = "#122e46", "#006f73", "#b84620"
MORADO, GRIS, REJILLA = "#805084", "#95a5b1", "#dbe4ea"
ESTILO = {
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": TINTA,
    "axes.labelcolor": TINTA, "axes.edgecolor": "#748e9d",
    "xtick.color": TINTA, "ytick.color": TINTA, "axes.axisbelow": True,
    "xtick.labelsize": 10, "ytick.labelsize": 10,
    "axes.labelsize": 11, "pdf.fonttype": 42, "figure.facecolor": "white",
    "savefig.facecolor": "white", "axes.unicode_minus": True,
}
ZETAS = np.arange(-2, 5)*.8
# El color identifica el montaje, el trazo ayuda si se imprime en gris.
LINEAS = {
    "Hf": (TINTA, "-", 2.4), "Hi": (COBRE, (0, (4, 2)), 2.0),
    "Hv": (MAR, (0, (1.4, 1.3)), 2.4),
    "Sr": (MAR, "-", 2.1), "Sd": (COBRE, (0, (5, 2)), 2.0),
    "Sv": (TINTA, (0, (4, 1.5, 1, 1.5)), 2.0),
    "campo": (MORADO, (0, (1.4, 1.4)), 2.4),
}


def numero(x, _=None):
    """Etiqueta escalar ya en mm, A/m o dB, con coma decimal."""
    return f"{x:g}".replace(".", ",").replace("-", "−")


def indice(v, punto):
    """Índice entero de la muestra más cercana en un vector v en mm."""
    return int(np.argmin(abs(v-punto)))


def nivel(a, factor=20.):
    """Logaritmo del módulo en unidades de referencia de 1 A/m o de 1.

    Con factor=20 devuelve dB de amplitud y con factor=1, logaritmo
    decimal. Los ceros físicos quedan en −∞ y el conductor sigue en NaN.
    """
    with np.errstate(divide="ignore", invalid="ignore"):
        return factor*np.log10(abs(a))


def simetria(v):
    """Extiende la última dimensión de una matriz par desde ρ≥0, sin duplicar 0."""
    return np.concatenate((v[..., :0:-1], v), axis=-1)


def plano_xy(r, valores, lim, fuente=False):
    """Corte XY complejo dentro de ±lim mm, con la muestra central incluida.

    Interpola linealmente los fasores a radio √(x²+y²), antes de calcular
    el módulo. Para el corte de la fuente en ζ=0 se tratan por separado
    los dos lados del hilo de radio 0,2 mm. Se excluye su interior.
    """
    eje = np.linspace(-lim, lim, 801)
    rho = np.hypot(eje[:, None], eje)
    if rho.max() > r[-1] + 1e-8:
        raise ValueError("El radio calculado no cubre las esquinas del plano XY.")
    if not fuente:
        return eje, np.interp(rho, r, valores)
    resultado = np.full_like(rho, np.nan, dtype=complex)
    for signo in (-1, 1):
        puntos = ((r-5)*signo >= .2-1e-10) & np.isfinite(valores)
        mascara = (rho-5)*signo >= .2-1e-10
        resultado[mascara] = np.interp(rho[mascara], r[puntos], valores[puntos])
    return eje, resultado


def exportar(fig, destino, nombre):
    """Guarda la lámina a 320 ppp y en PDF con texto y curvas vectoriales."""
    for sufijo in (".png", ".pdf"):
        fig.savefig(destino/(nombre+sufijo), dpi=320, bbox_inches=None)
    plt.close(fig)


def titulo(fig, titular, texto, dato):
    """Inserta la magnitud medida, la convención espacial y la excitación."""
    alto = fig.get_figheight()
    fig.text(.025, 1-.22/alto, titular, va="top", fontsize=19, weight="bold")
    fig.text(.975, 1-.28/alto, dato, ha="right", va="top", fontsize=12,
             color=MAR, weight="bold")
    fig.text(.025, 1-.66/alto, texto, fontsize=11, va="top")


def pie(fig, primera, segunda):
    """Añade dos líneas de interpretación física de cada lámina."""
    alto = fig.get_figheight()
    fig.add_artist(Line2D([.025, .975], [.67/alto]*2, transform=fig.transFigure,
                          lw=.85, color="#aec3cc"))
    fig.text(.025, .46/alto, primera, fontsize=10.6, va="center")
    fig.text(.025, .21/alto, segunda, fontsize=10.6, va="center")


def imagen(ax, eje, vertical, A, escala, color, factor):
    """Dibuja planos en mm con centros de muestra y una escala logarítmica común.

    A contiene fasores. La máscara gris identifica el interior del hilo.
    Los valores por debajo del mínimo se muestran con el primer color.
    """
    dx, dy = (eje[1]-eje[0])/2, (vertical[1]-vertical[0])/2
    valores = nivel(A, factor)
    valores[np.isneginf(valores)] = escala.vmin-1
    im = ax.imshow(valores, origin="lower", interpolation="nearest", aspect="auto",
                   extent=(eje[0]-dx, eje[-1]+dx, vertical[0]-dy, vertical[-1]+dy),
                   cmap=color, norm=escala)
    ax.set(xlim=(eje[0], eje[-1]), ylim=(vertical[0], vertical[-1]))
    ax.tick_params(length=3.4, width=.7, pad=3)
    ax.xaxis.set_major_formatter(FuncFormatter(numero))
    ax.yaxis.set_major_formatter(FuncFormatter(numero))
    return im


def mapas(d, destino, campo):
    """Construye nueve cortes de H [A/m] o S21 [adimensional] en mm.

    La fuente tiene z=ζ, la lente y el control z=8 mm+ζ. Los planos
    meridianos usan la misma solución por simetría de rotación.
    Para S21 se fija ζ al pico axial muestreado del modelo reactivo.
    """
    r, z = d["r"], d["z"]
    j = indice(z, 0) if campo else int(np.argmax(abs(d["Sr"][:, 0])))
    corte = numero(round(float(z[j]), 4))
    if campo:
        claves, ancho, factor = ("Hf", "Hi", "Hv"), 10, 1.
        texto = [("a   Fuente", "En vacío", "z = ζ"),
                 ("b   Imagen", "Con lente", "z = 8 mm + ζ"),
                 ("c   Control", "Sin lente", "z = 8 mm + ζ")]
        cabecera = ("Campo magnético longitudinal",
                    "La línea discontinua marca el plano XY. En XZ e YZ se amplía dos veces la escala vertical para mostrar el detalle.",
                    "3 GHz    ·    Corriente de 1 A")
        cierre = ("La lente se resuelve con elementos finitos por modo y el campo se reconstruye con una integral radial. El gris delimita el hilo.",
                  "Los cortes XZ e YZ coinciden por simetría circular. La estructura transversal de la imagen cambia al desplazar el plano de lectura.")
        limites, paleta = (0, 3.5), "magma"
        etiqueta = r"$\log_{10}(|H_z|\,/\,1\,\mathrm{A\,m^{-1}})$"
        nombre = "01_cortes_H"
    else:
        claves, ancho, factor = ("Sr", "Sd", "Sv"), 5, 20.
        texto = [("a   Reactiva", "Con lente", ""),
                 ("b   Dinámica", "Con lente", ""),
                 ("c   Reactiva", "Sin lente", "")]
        cabecera = ("Transmisión entre espiras",
                    "Se usa z = 8 mm + ζ. La línea discontinua marca el mismo plano XY en las tres redes, en el máximo axial muestreado de la red a.",
                    "3 GHz    ·    Carga de 0 Ω")
        cierre = ("Se integra el flujo en el receptor y se resuelve la red de dos puertos. La fila b incluye radiación y reflexión en las impedancias propias.",
                  "El máximo cambia al incluir las pérdidas propias. XZ e YZ coinciden por simetría. Los niveles inferiores a −60 dB comparten el primer color.")
        limites, paleta = (-60, 0), "viridis"
        etiqueta = r"$20\,\log_{10}|S_{21}|$  (dB)"
        nombre = "02_cortes_S"
    color = plt.get_cmap(paleta).with_extremes(bad=GRIS)
    escala = Normalize(*limites)
    n = indice(r, ancho)+1
    eje = np.r_[-r[n-1:0:-1], r[:n]]
    # XY conserva las distancias. En H la exageración vertical en XZ e YZ
    # es de 2, en S21 es de 1. Las etiquetas mantienen las unidades reales.
    W, H = 13.9, 9.95
    altura = 1.968
    cajas = [(2.16, altura), (4.82, 4.10), (9.55, 4.10)]
    fig = plt.figure(figsize=(W, H))
    titulo(fig, *cabecera)
    columnas = [f"XY    ·    ζ = {corte} mm", "XZ    ·    y = 0", "YZ    ·    x = 0"]
    for (xin, w), col in zip(cajas, columnas):
        fig.text((xin+w/2)/W, 1-1.16/H, col, fontsize=12, color=MAR, weight="bold",
                 va="center", ha="center")
    for i, (clave, rotulo) in enumerate(zip(claves, texto)):
        y0 = H-1.42-altura-i*2.23
        centro = y0 + altura/2
        fig.text(.021, (centro+.18)/H, rotulo[0], weight="bold", fontsize=12, va="center")
        fig.text(.021, (centro-.10)/H, rotulo[1], fontsize=10.8, va="center")
        fig.text(.021, (centro-.36)/H, rotulo[2], fontsize=10.3, va="center")
        plano = d[clave]
        eje_xy, xy = plano_xy(r, plano[j], ancho, fuente=clave=="Hf")
        longitudinal = simetria(plano[:, :n])
        for k, (xin, w) in enumerate(cajas):
            ax = fig.add_axes([xin/W, y0/H, w/W, altura/H])
            if k == 0:
                im = imagen(ax, eje_xy, eje_xy, xy, escala, color, factor)
                ax.set_yticks(np.linspace(-ancho, ancho, 5))
                ax.set_ylabel("y (mm)", labelpad=3)
            else:
                im = imagen(ax, eje, z, longitudinal, escala, color, factor)
                ax.set_yticks(ZETAS)
                if k == 1:
                    ax.set_ylabel("ζ (mm)", labelpad=3)
                ax.axhline(z[j], color=TINTA, lw=1.55, dashes=(3.6, 3.0), alpha=.85)
                ax.axhline(z[j], color="white", lw=.95, dashes=(5.87, 4.9))
            ax.set_xticks(np.linspace(-ancho, ancho, 5))
            if i < 2:
                ax.tick_params(labelbottom=False)
            else:
                ax.set_xlabel("y (mm)" if k == 2 else "x (mm)", labelpad=3)
    cax = fig.add_axes([3.25/W, 1.14/H, 10.13/W, .16/H])
    fig.text(.028, 1.20/H, etiqueta, va="center", fontsize=12)
    fig.colorbar(im, cax=cax, orientation="horizontal", extend="both" if campo else "min",
                 ticks=np.arange(0, 3.51, .5) if campo else np.arange(-60, 1, 10),
                 format=FuncFormatter(numero), extendfrac=.02)
    pie(fig, *cierre)
    exportar(fig, destino, nombre)


def ejes_perfiles(cabecera, leyenda):
    """Prepara cuatro paneles y una leyenda compartida de magnitudes físicas."""
    W, H = 13.5, 8.97
    fig = plt.figure(figsize=(W, H))
    titulo(fig, *cabecera)
    trazos = []
    for clave, texto in leyenda:
        color, estilo, grosor = LINEAS[clave]
        trazos.append(Line2D([], [], color=color, lw=grosor, ls=estilo, label=texto))
    fig.legend(handles=trazos, loc="center", bbox_to_anchor=(.5, 1-1.20/H),
               ncol=len(trazos), frameon=False, fontsize=10.9, handlelength=3.5,
               columnspacing=2.)
    paneles = []
    for y in (4.72, 1.43):
        for x in (.93, 7.53):
            ax = fig.add_axes([x/W, y/H, 5.61/W, 2.35/H])
            ax.grid(color=REJILLA, linewidth=.7, zorder=0)
            ax.spines[["top", "right"]].set_visible(False)
            ax.tick_params(length=3.4, pad=5)
            ax.xaxis.set_major_formatter(FuncFormatter(numero))
            ax.yaxis.set_major_formatter(FuncFormatter(numero))
            paneles.append(ax)
    return fig, paneles


def curva(ax, x, valores, clave):
    """Traza un perfil ya expresado en A/m o dB, con x en mm."""
    color, estilo, grosor = LINEAS[clave]
    ax.plot(x, valores, c=color, ls=estilo, lw=grosor)


def perfiles_h(d, destino):
    """Compara transversal y axialmente |Hz| [A/m] sin normalizar amplitudes.

    Los tres cortes transversales comparan coordenadas locales iguales.
    El interior del hilo se omite solo en Hf, como en la integral de línea.
    """
    z, r = d["z"], d["r"]
    x = np.r_[-r[:0:-1], r]
    cabecera = ("Perfiles del campo sin receptor",
                "El origen local ζ = 0 está en la espira para la fuente y en z = 8 mm para la imagen y el control. Los cuatro paneles usan la misma escala.",
                "3 GHz    ·    Corriente de 1 A")
    leyenda = [("Hf", "Fuente en vacío"), ("Hi", "Imagen con lente"),
               ("Hv", "Control sin lente")]
    fig, paneles = ejes_perfiles(cabecera, leyenda)
    for j, (ax, rotulo, pos) in enumerate(zip(paneles, "abcd", [-1.2, 0., 1.2, None])):
        if pos is not None:
            k = indice(z, pos)
            etiqueta = f"{rotulo}    Corte transversal en ζ = {numero(z[k])} mm"
            ax.set(xlim=(-10, 10), xticks=np.linspace(-10, 10, 9), xlabel="x (mm)")
            if j == 1:
                for xc in [-5, 5]:
                    ax.axvspan(xc-.2, xc+.2, color=GRIS, alpha=.35, lw=0)
            for clave, _ in leyenda:
                curva(ax, x, abs(simetria(d[clave][k])), clave)
        else:
            etiqueta = f"{rotulo}    Perfil longitudinal sobre el eje"
            ax.set(xlim=(z[0], z[-1]), xticks=ZETAS, xlabel="ζ (mm)")
            for clave, _ in leyenda:
                curva(ax, z, abs(d[clave][:, 0]), clave)
        ax.set_title(etiqueta, loc="left", fontsize=12, pad=8, weight="bold")
        ax.set(yscale="log", ylabel=r"$|H_z|$  (A/m)", ylim=(.7, 4200.),
               yticks=[1., 10., 100., 1000.])
        ax.yaxis.set_major_formatter(FuncFormatter(numero))
        ax.yaxis.set_minor_locator(NullLocator())
    pie(fig, "La espira libre se calcula por integración de la corriente y la lente por elementos finitos e inversión de Hankel. El gris indica el hilo.",
        "En ζ = 1,2 mm los perfiles de fuente e imagen casi coinciden. Sobre el eje, el campo con lente decrece al alejarse de la placa.")
    exportar(fig, destino, "03_perfiles_H")


def perfiles_s(d, destino):
    """Perfiles de S21 y contraste con el campo sin detector a corriente fija.

    Arriba se conserva el nivel absoluto de transmisión en dB. Abajo cada
    amplitud se divide por su máximo axial en el intervalo y se expresa en
    dB relativos. No se interpreta |Hz|² como potencia electromagnética.
    """
    z, r = d["z"], d["r"]
    x = np.r_[-r[:0:-1], r]
    j = int(np.argmax(abs(d["Sr"][:, 0])))
    corte = numero(round(float(z[j]), 4))
    cabecera = ("Transmisión y campo sobre el eje",
                "El plano imagen está en ζ = 0. En c y d cada amplitud se expresa en dB respecto de su máximo axial. Las escalas verticales son distintas.",
                "3 GHz    ·    Carga de 0 Ω")
    leyenda = [("Sr", "Reactiva con lente"), ("Sd", "Dinámica con lente"),
               ("Sv", "Reactiva sin lente"), ("campo", r"$|H_z|$ sin detector")]
    fig, paneles = ejes_perfiles(cabecera, leyenda)
    titulos = ["a    Transmisión sobre el eje", f"b    Transmisión transversal en ζ = {corte} mm",
               "c    Con lente, amplitudes relativas", "d    Sin lente, amplitudes relativas"]
    for i, (ax, texto) in enumerate(zip(paneles, titulos)):
        ax.set_title(texto, loc="left", fontsize=12, pad=8, weight="bold")
        if i == 1:
            ax.set(xlim=(-5, 5), xticks=np.arange(-5, 6), xlabel="x (mm)")
        else:
            ax.set(xlim=(z[0], z[-1]), xticks=ZETAS, xlabel="ζ (mm)")
        if i < 2:
            ax.set(ylim=(-46, 2), yticks=np.arange(-40, 1, 10),
                   ylabel=r"$20\,\log_{10}|S_{21}|$  (dB)")
            for clave in ("Sr", "Sd", "Sv"):
                if i == 0:
                    curva(ax, z, nivel(d[clave][:, 0]), clave)
                else:
                    curva(ax, x, nivel(simetria(d[clave][j])), clave)
        else:
            ax.set_ylabel("Amplitud relativa (dB)")
            if i == 2:
                claves = ("Sr", "Sd", "Hi")
                ax.set(ylim=(-36, 2), yticks=np.arange(-35, 1, 5))
            else:
                claves = ("Sv", "Hv")
                ax.set(ylim=(-10.5, .6), yticks=np.arange(-10, 1, 2))
            for clave in claves:
                valor = abs(d[clave][:, 0])
                curva(ax, z, nivel(valor/valor.max()), "campo" if clave[0]=="H" else clave)
    paneles[0].axvline(z[j], ls=":", lw=1, color="#7b909e", zorder=1)
    pie(fig, "La red usa el flujo en toda la espira. El panel b compara los tres casos en el plano del máximo axial muestreado de la red reactiva con lente.",
        "Con lente, la transmisión presenta un máximo interior mientras el campo sin detector decrece. Sin lente, ambas curvas decrecen en esta ventana.")
    exportar(fig, destino, "04_perfiles_S")


def graficar(d, destino):
    """Genera los cuatro pares de PNG y PDF en la carpeta destino.

    d contiene r y z en mm (ρ y ζ locales). Hf, Hi y Hv son fasores de
    Hz en A/m para fuente, imagen y control. Sr, Sd y Sv son los coeficientes
    S21 de la red reactiva con lente, dinámica con lente y reactiva sin lente.
    Cada matriz tiene forma (len(z), len(r)). Salidas solo en disco.
    """
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    # Materializar solo las variables utilizadas, incluso si d es un NPZ.
    valores = {k: d[k] for k in ["r", "z", "Hf", "Hi", "Hv", "Sr", "Sd", "Sv"]}
    with plt.rc_context(ESTILO):
        mapas(valores, destino, True)
        mapas(valores, destino, False)
        perfiles_h(valores, destino)
        perfiles_s(valores, destino)
