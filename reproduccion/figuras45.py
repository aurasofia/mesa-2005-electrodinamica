"""Figuras 4 y 5 de Mesa et al. (2005). Simulación de red y optimización."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from optimizacion import curva_maxima
from sistema_dos_puertos import resolver, ecuacion_5


AZUL, VERDE, ROJO = "#12324a", "#007c83", "#bd5023"
XL, YL = r"$|X_{11}|/Z_0$", r"$|X_{12}|/Z_0$"
ESTILO = {"font.family": "DejaVu Sans", "font.size": 11,
          "axes.titleweight": "bold", "axes.titlesize": 12,
          "axes.labelsize": 12, "axes.labelcolor": AZUL, "text.color": AZUL,
          "axes.edgecolor": "#90a6b2", "xtick.color": AZUL, "ytick.color": AZUL,
          "xtick.labelsize": 10, "ytick.labelsize": 10,
          "pdf.fonttype": 42, "axes.axisbelow": True}


def guardar(fig, base):
    """Exporta la figura de red sin cambiar escalas. Recibe figura y ruta base.

    Guarda PNG de 300 ppp y PDF vectorial y cierra la figura, sin retorno.
    Las dos gráficas muestran razones adimensionales.
    """
    for ext in [".pdf", ".png"]:
        fig.savefig(base.with_suffix(ext), dpi=300, bbox_inches="tight", pad_inches=.13)
    plt.close(fig)


def superficie(X, Y, modulo, curva, base):
    """Grafica |S21| para dos antenas iguales puramente reactivas (figura 4).

    X e Y son las mallas de reactancias normalizadas, modulo es la salida
    de la red en valor absoluto y curva contiene los óptimos numéricos.
    Todas las cantidades son adimensionales. Escribe los archivos en base.
    """
    fig = plt.figure(figsize=(11.3, 4.65))
    a = fig.add_axes([.005, .07, .405, .88], projection="3d")
    a.set_title("a   Transmisión entre puertos", pad=8)
    # La superficie usa una submalla para aligerar el PDF. El mapa usa todo.
    a.plot_surface(X, Y, modulo, cmap="viridis", vmin=0, vmax=1,
                   rcount=76, ccount=76, linewidth=.13, edgecolor="#15304238")
    a.set(xlabel=XL, ylabel=YL, zlabel=r"$|S_{21}|$", xlim=(0, 3),
          ylim=(0, 3), zlim=(0, 1), xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3],
          zticks=[0, .5, 1])
    a.view_init(elev=28, azim=-51)
    a.set_box_aspect((1, 1, .65), zoom=.97)
    for axis in [a.xaxis, a.yaxis, a.zaxis]:
        axis.set_pane_color((.97, .98, .99, 1))
    b = fig.add_axes([.535, .16, .325, .79])
    b.set_title("b   Máximo para cada reactancia propia", pad=8)
    mapa = b.pcolormesh(X, Y, modulo, shading="nearest", cmap="viridis",
                        vmin=0, vmax=1, edgecolors="face", linewidth=.45)
    b.plot(curva[:, 0], curva[:, 3], lw=2, color=AZUL, label="Óptimo numérico")
    b.set(xlabel=XL, ylabel=YL, xlim=(0, 3), ylim=(0, 3), aspect="equal")
    b.legend(loc="upper left", framealpha=.95, fontsize=9)
    c = fig.add_axes([.886, .16, .016, .79])
    fig.colorbar(mapa, cax=c, label=r"$|S_{21}|$").solids.set_rasterized(False)
    guardar(fig, base)


def optimo(curva, base):
    """Grafica el óptimo y el error en la figura 5 del modelo reactivo ideal.

    curva contiene las columnas adimensionales de curva_maxima. Sólo se
    escalan los errores por 10⁸ para facilitar la lectura. Escribe en base.
    """
    x, _, _, y, _, referencia, error = curva.T
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.1), layout="constrained",
                               gridspec_kw={"width_ratios": [1.2, 1]})
    for ax in (a, b):
        ax.grid(color="#dce6eb", lw=.65)
        ax.set(xlabel=XL, xlim=(0, 3))
        ax.spines[["right", "top"]].set_visible(False)
    a.set_title("a   Acoplamiento de máxima transmisión", loc="left", pad=10)
    a.set(ylabel=YL + " óptimo", ylim=(.5, 3.32), yticks=np.arange(.5, 3.1, .5))
    a.plot(x, referencia, color=VERDE, lw=2.5, label="Condición analítica")
    a.plot(x, y, "o", color=ROJO, ms=4.8, mfc="white", mew=1.35, clip_on=False,
           markevery=max(1, len(x)//15), label="Optimización numérica")
    a.axhline(3., color="#778d9b", lw=1., ls="--")
    a.text(.06, 3.055, "Límite gráfico de Mesa", fontsize=9, color="#526979")
    a.legend(loc="upper left", bbox_to_anchor=(.0, .83), frameon=False, fontsize=10)
    b.set_title("b   Error absoluto del óptimo", loc="left", pad=10)
    b.set_ylabel(r"$|y_{\rm num}-y_{\rm analítico}|$  ($10^{-8}$)")
    b.vlines(x, 0, error*1e8, lw=.85, color="#87aaa9")
    b.scatter(x, error*1e8, color=VERDE, s=10, zorder=3, clip_on=False)
    b.set_ylim(bottom=0)
    guardar(fig, base)


def ejecutar(destino, rapido=False):
    """Calcula la red de las figuras 4 y 5 y devuelve errores de validación.

    destino es la carpeta raíz, rapido reduce los muestreos. Para Z0=50 Ω
    y a=(1,0) √W, resuelve la red en 0≤x,y≤3 y optimiza fuera si hace falta.
    Guarda CSV de cantidades adimensionales y figuras. Los errores en S,
    potencia relativa y posición de la cresta son máximos absolutos.
    """
    destino = Path(destino)
    datos, figuras = destino / "resultados", destino / "figuras"
    datos.mkdir(parents=True, exist_ok=True)
    figuras.mkdir(parents=True, exist_ok=True)
    r = np.linspace(0, 3, 31 if rapido else 151)
    X, Y = np.meshgrid(r, r)
    z0 = 50.
    I, V, b = resolver(-1j*z0*X, -1j*z0*Y, -1j*z0*X, z0)
    s11, s21 = b[..., 0], b[..., 1]
    referencia = ecuacion_5(X, Y)
    error = np.abs(s21 - referencia)
    balance = np.abs(abs(s11)**2 + abs(s21)**2 - 1)
    tabla = np.column_stack([v.ravel() for v in (X, Y, s11.real, s11.imag,
                             s21.real, s21.imag, abs(s21), referencia.real,
                             referencia.imag, error, balance)])
    np.savetxt(datos / "fig4.csv", tabla, fmt="%.16g", delimiter=",", comments="",
               header="x,y,S11_re,S11_im,S21_re,S21_im,abs_S21,"
                      "eq5_re,eq5_im,error_S21_abs,error_balance")
    curva = curva_maxima(r)
    np.savetxt(datos / "fig5.csv", curva, fmt="%.16g", delimiter=",", comments="",
               header="x,y_barrido,tope,y_optimo,abs_S21_max,y_teorico,error_y_abs")
    with plt.rc_context(ESTILO):
        superficie(X, Y, abs(s21), curva, figuras / "fig4")
        optimo(curva, figuras / "fig5")
    return {"n_por_eje": int(len(r)), "error_ec5": float(error.max()),
            "error_potencia": float(balance.max()),
            "error_optimo": float(curva[:, -1].max()),
            "y_en_x3": float(curva[-1, 3]),
            "error_modulo_max": float(abs(curva[:, 4] - 1).max())}


if __name__ == "__main__":
    print(ejecutar(Path(__file__).resolve().parent))
