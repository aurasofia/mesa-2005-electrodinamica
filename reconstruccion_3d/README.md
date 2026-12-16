# Campo y transmisión en 3D · Mesa et al. (2005)

Abre **[Mesa_3D_interactivo.html](Mesa_3D_interactivo.html)** en el navegador. Funciona sin conexión. En «Fuente e imagen» selecciona XY y alterna entre −1,2 y +1,2 mm. Después compara las dos redes en «Isosuperficie» y activa «Abrir por la mitad» para ver la cresta de transmisión.

El [informe](Informe_3D_Mesa.pdf) y las [figuras](figuras/) en PDF y PNG acompañan al visor. Las figuras 01–04 muestran cortes y perfiles, 05–08 cuantifican errores, convergencia, fidelidad y espectro, y 09–11 comparan volúmenes y el control sin lente. La figura 12 traza la cresta de adaptación y los cruces de media amplitud. La 13 muestra el módulo del campo vectorial con la misma escala que la 09.

## Reproducir en macOS o Linux

Desde la carpeta `reconstruccion_3d`, crea un entorno local. Se probaron Python 3.9.6, NumPy 2.0.2, SciPy 1.13.1, Matplotlib 3.9.4, pypdf 6.21.4 y Node.js 24.22.3. Node.js se usa para regenerar las láminas 09–11 y 13 y comprobar el motor del visor. No requiere paquetes de npm.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m unittest discover -s tests -v
python3 ejecutar_3d.py --rapido --sin-laminas
```

La prueba rápida escribe en `rapido/`. Para regenerar los resultados completos en esta carpeta, con `node` disponible, ejecuta en orden

```bash
python3 ejecutar_3d.py
python3 informe.py
```

El primer comando actualiza `datos/`, `figuras/` y el visor. El segundo genera `Informe_3D_Mesa.pdf` a partir de la corrida completa. Para conservar las salidas entregadas, usa `python3 ejecutar_3d.py --destino otra_corrida`. La orden `python3 informe.py --destino otra_corrida` genera también el informe en esa carpeta. Sin Node.js, `--sin-laminas` mantiene el cálculo y el HTML y omite las cuatro láminas estáticas.

La comprobación opcional del motor se ejecuta con `node tests/test_motor.js`. Los volúmenes NPZ están en Git LFS. Para obtenerlos consulta la [guía general](../README.md). Los nueve módulos de `nucleo/` son copias del proyecto anterior. Esta ampliación funciona por separado. Si ambas carpetas están juntas, puedes verificar la integridad del original desde aquí.

```bash
(cd ../reproduccion && shasum -a 256 -c SHA256SUMS.txt)
```

## Leer los datos

La coordenada local ζ recorre de −1,6 a +3,2 mm. Para la espira aislada, z = ζ. En la imagen y en el control sin lente, z = 8 mm + ζ.

| Archivo en `datos/` | Contenido |
|---|---|
| `campos.npz` | Fasores en matrices (ζ, ρ), ejes `z` y `r` en mm. El paso completo es 0,01 mm. |
| `volumenes_xyz.npz` | Módulos para visualizar, orden (ζ, y, x). |
| `perfiles.csv`, `anchos.csv` | Cortes, máximos y FWHM por interpolación. La FWHM usa media amplitud. La columna de potencia usa la mitad del máximo de la potencia transmitida. Las celdas vacías indican medidas no aplicables o sin dos cruces. |
| `fidelidad.csv`, `errores_por_plano.csv`, `error_radial.npz` | Comparación con la espira aislada, sin reajustar fase ni amplitud. |
| `convergencia.csv`, `convergencia_anchos.csv` | Refinamiento de FEM, cuadratura y corte espectral en el primero. Sensibilidad al muestreo de perfiles en el segundo. |
| `resumen.json` | Métricas, controles, cresta de adaptación y banda espectral. |

En `campos.npz`, **H** y **R** indican Hz y Hρ en A/m para 1 A. Los sufijos **f**, **i** y **v** identifican la fuente aislada, la imagen con placa y el control en vacío. El interior del hilo se marca con NaN en la fuente. **Sr** y **Sd** son S₂₁ de las redes reactiva y dinámica con lente. **Sv** y **Sdv** corresponden a los mismos modelos sin lente.

Para extraer por ejemplo el plano ζ = +1,2 mm, usa los fasores complejos originales. La función devuelve Hx, Hy, Hz y los cuatro escaneos de transmisión. Las componentes de H en un plano de observación se calculan a corriente fija, con el receptor ausente.

```python
import numpy as np
from reconstruir import plano

with np.load("datos/campos.npz") as archivo:
    d = dict(archivo)
j = np.argmin(abs(d["z"] - 1.2))
x = np.linspace(-10, 10, 401)
p = plano(d, j, x, x)
vector_imagen = np.stack([p["Hxi"], p["Hyi"], p["Hzi"]], axis=-1)
error_axial = np.abs(p["Hzi"] - p["Hzf"])
transmision_dinamica = np.abs(p["Sd"])
```

En `volumenes_xyz.npz`, los ejes en mm son `x`, `y`, `zeta` y `z_detector`. Los campos Hf, Hi y Hv de ese archivo son módulos de la componente z. Los demás cubos son módulos de S₂₁. Los valores de M y L en `campos.npz` están en henrios. Los CSV usan punto decimal y coma como separador.

El visor interpola módulos cada 0,02 mm en la corrida completa. Consulta los anchos refinados en la sección `convergencia` de `resumen.json`, calculados directamente sobre el espectro FEM.

Las vistas de volumen integran color y opacidad por rayos ortográficos. Las superficies muestran el primer cruce del nivel a lo largo del rayo. El brillo del sombreado facilita interpretar la orientación. Para consultar amplitudes locales usa los cortes. Los controles de perspectiva y opacidad son comunes al par. La rotación alrededor de z apenas cambia una vista completa debido a la simetría. La opción «Abrir por la mitad» deja y ≥ 0.

Antes de regenerar los resultados, puedes comprobar los archivos entregados con `shasum -a 256 -c SHA256SUMS.txt`. Los PDF regenerados pueden incluir una fecha de creación distinta.

## Alcance físico

Galerkin discretiza la placa en z para cada componente espectral. La reconstrucción usa simetría circular y conserva las tres coordenadas. Se suponen medio efectivo infinito en el plano, corriente uniforme y espiras paralelas a 3 GHz. Los anchos de transmisión describen la localización de una fuente conocida. La red reactiva admite varios puntos de adaptación y el campo sin detector carece de máximo axial interior en esta ventana. La escala λ₀/2 sirve de comparación. Resolver dos fuentes exigiría otra prueba.

Referencia principal · [F. Mesa et al., Physical Review B 72, 235117 (2005)](https://doi.org/10.1103/PhysRevB.72.235117).
