# Lente plana de metamaterial y localización de una espira en 3D

**Electrodinámica II · Simulación numérica y métodos variacionales**

¿Por qué la transmisión entre dos espiras alcanza un máximo cerca del plano imagen si el campo magnético sobre el eje decrece con la distancia? Este proyecto reproduce el modelo de [Mesa et al., *Physical Review B* 72, 235117 (2005)](https://doi.org/10.1103/PhysRevB.72.235117) y compara en tres dimensiones el campo de la fuente, el de la imagen y la señal recibida por una segunda antena.

[Resumen de dos páginas](reproduccion/documentacion/Resumen_equipo.pdf) · [Guía matemática](reproduccion/documentacion/Guia_completa_metodos_numericos_Mesa_2005.pdf) · [Informe de reproducción](reproduccion/documentacion/Informe_Mesa_2005.pdf) · [Informe 3D](reconstruccion_3d/Informe_3D_Mesa.pdf) · [Visor HTML](reconstruccion_3d/Mesa_3D_interactivo.html)

![Campo axial de la espira aislada y de la imagen. Arriba se integran los volúmenes. Abajo se compara el nivel de 160 A/m.](reconstruccion_3d/figuras/09_volumen_H.png)

*Los dos paneles comparten perspectiva, escala logarítmica y opacidad. La coordenada local ζ se mide desde la espira en la izquierda y desde el plano imagen en la derecha. La comparación conserva la ganancia y la fase de los campos en el cálculo del error.*

## Cómo explorar el proyecto

| Objetivo | Dónde empezar |
|---|---|
| Entender el montaje, las condiciones de frontera y la formulación débil | [Fundamentos](reproduccion/documentacion/01_fundamentos.md), [métodos numéricos](reproduccion/documentacion/02_metodos.md) y [procedencia de los parámetros](reproduccion/documentacion/parametros.csv) |
| Reproducir las figuras 4 a 7 y estudiar las cargas | [Guía de la primera etapa](reproduccion/README.md), [máximos axiales](reproduccion/resultados/maximos.csv) y [resultados comentados](reproduccion/documentacion/05_resultados.md) |
| Comparar el campo y el barrido del receptor | [Guía de la segunda etapa](reconstruccion_3d/README.md), [perfiles de campo](reconstruccion_3d/figuras/03_perfiles_H.png) y [anchuras de transmisión](reconstruccion_3d/figuras/12_localizacion.png) |
| Revisar la fidelidad de la imagen y el control sin placa | [Mapas de error](reconstruccion_3d/figuras/05_errores.png), [tabla de errores](reconstruccion_3d/datos/fidelidad.csv) y [control en vacío](reconstruccion_3d/figuras/11_control.png) |
| Auditar el desarrollo | [Árbol de dependencias](docs/arbol-dependencias.md), [flujo de trabajo con IA y validaciones](docs/metodologia-ia.md) y [controles de convergencia](reproduccion/documentacion/06_validacion.md) |

Para explorar los volúmenes, descarga el archivo HTML o abre la copia del repositorio en un navegador local. El visor incorpora los datos y el motor gráfico. No necesita servidor, conexión a Internet ni paquetes de npm. Arrastra cualquiera de los dos paneles para girarlos juntos. La opción **Abrir por la mitad** hace visible el giro azimutal en este montaje cilíndrico. En **XY** alterna ζ = −1,2, 0 y +1,2 mm antes de pasar a **XZ** o **YZ**. Para medir valores puntuales utiliza los cortes.

## Hipótesis y resultados de referencia

La fuente está en z = 0. La placa, de espesor d = 4 mm, ocupa el intervalo entre 2 y 6 mm. El plano imagen teórico está en z = 2d = 8 mm. Las espiras paralelas tienen radio 5 mm y el hilo tiene radio 0,2 mm. A 3 GHz se supone un medio efectivo transversalmente infinito, con $\varepsilon_r=\mu_r=-1+0{,}001i$ y dependencia temporal $e^{-i\omega t}$.

- **Campo de la fuente y de la imagen.** Se fija una corriente eficaz de 1 A y se calcula el campo sin receptor. La referencia en vacío se obtiene por integración de la espira retardada. La placa se resuelve por Galerkin lineal para cada modo TE, con condiciones salientes. La inversión de Hankel recupera $H_z$ y $H_\rho$. La simetría permite evaluar las tres coordenadas mediante $\rho=\sqrt{x^2+y^2}$.
- **Transmisión.** Se integra el flujo en todo el disco receptor y se resuelve una red de dos puertos de 50 Ω con 1 W incidente. El barrido cambia la posición del centro del receptor. La etapa inicial compara resistencias adicionales de 0, 100, 500, 1000 y 5000 Ω.
- **Validación.** Se comparan la solución de Maxwell, una discretización de diferencias finitas, la referencia modal analítica y controles independientes en vacío. Se ensayan seis mallas, distintos órdenes de cuadratura y cortes del espectro evanescente.

Para R = 0 Ω, la posición y las anchuras del módulo de $S_{21}$ se obtienen de los [perfiles refinados](reconstruccion_3d/datos/resumen.json). FWHM representa la distancia entre los dos cruces al 50 % de la amplitud. X e Y se miden en el plano del máximo axial de cada modelo.

| Modelo | Pico sobre el eje (mm) | Δz frente a 8 mm | FWHM X e Y (mm) | FWHM Z (mm) | Pico (dB) |
|---|---:|---:|---:|---:|---:|
| Reactivo con lente | 7,830 | −0,170 mm | 2,260 | 0,641 | 0,00 |
| Dinámico con lente | 7,871 | −0,129 mm | 2,758 | 0,961 | −4,84 |
| Reactivo en vacío | Sin pico interior | — | 12,959 a z = 8 mm | — | — |

El campo sin detector carece de un máximo axial interior en la ventana medida. En el modelo reactivo, el máximo de transmisión pertenece a una cresta de posiciones adaptadas. Aunque los anchos son menores que la referencia convencional de difracción de 49,97 mm, **localizar una espira conocida y resolver dos fuentes próximas son problemas distintos**.

La fidelidad también depende de la profundidad. El error relativo de $H_z$ en norma $L^2$ es del 9,53 % a 1,2 mm detrás del plano imagen y del 319,89 % al integrar el cilindro completo de 10 mm de radio y ζ entre −1,6 y +3,2 mm. La amplificación cerca de la placa domina esta última medida. Los errores conservan las amplitudes originales y excluyen la misma sección del alambre en ambos campos.

## Árbol de directorios

~~~text
mesa-2005-electrodinamica/
├── README.md
├── requirements.txt               Dependencias directas con versiones
├── requirements-lock.txt          Entorno Python completo de verificación
├── .nvmrc                         Versión de Node.js
├── .gitattributes                 Reglas de Git LFS y finales de línea
├── .gitignore                     Exclusiones de entorno y material externo
├── docs/
│   ├── arbol-dependencias.md
│   ├── metodologia-ia.md
│   └── referencias.bib
├── herramientas/
│   └── verificar.py               Integridad y comparación de corridas
├── reproduccion/
│   ├── ejecutar_todo.py            Experimentos de red y Maxwell
│   ├── *.py                       Discretización, puertos, gráficas y controles
│   ├── documentacion/             Fuentes editables, PDF y notas de Obsidian
│   ├── figuras/                   14 figuras en PNG y PDF
│   ├── resultados/                CSV, métricas y pruebas
│   ├── tests/
│   └── SHA256SUMS.txt
└── reconstruccion_3d/
    ├── ejecutar_3d.py              Barrido tridimensional con y sin lente
    ├── nucleo/                    Nueve módulos comunes de la primera etapa
    ├── *.py                       Campos, errores, FWHM, espectro e informe
    ├── datos/                     Fasores, cubos, perfiles y convergencia
    ├── figuras/                   13 figuras en PNG y PDF
    ├── visor/                     Plantilla y código JavaScript
    ├── tests/
    ├── Mesa_3D_interactivo.html
    ├── Informe_3D_Mesa.pdf
    └── SHA256SUMS.txt
~~~

Cada etapa tiene también su propia guía de uso y sus requisitos mínimos. Las dos se pueden ejecutar por separado. Los nueve módulos compartidos son copias idénticas para conservar la autonomía de las dos entregas.

## Árbol de dependencias del código

~~~text
reproduccion/ejecutar_todo.py
├── figuras45 → optimizacion → sistema_dos_puertos
├── espectro_angular → fem_espectral, inductancias, parametros
├── simulaciones → sistema_dos_puertos, datos
├── validacion → fdfd_espectral, green_referencia, fft_control
└── graficas → figuras y controles

reconstruccion_3d/ejecutar_3d.py
├── reconstruir → nucleo/ → modos TE, campos y puertos
├── fidelidad → errores y controles vectoriales
├── resolucion, localizacion → perfiles y anchuras
├── convergencia, espectro_util → pruebas de malla y banda espacial
├── cortes → planos XY, XZ, YZ y perfiles
└── volumen → visor/plantilla.html y visor/motor.js
    └── Node.js → visor/placas.js → láminas volumétricas

reconstruccion_3d/informe.py
└── datos JSON y CSV + 13 láminas PDF → informe 3D
~~~

El [mapa detallado](docs/arbol-dependencias.md) identifica las importaciones, los objetos en memoria y las entradas y salidas de cada función principal.

## Instalación y datos grandes

El repositorio es privado. Se necesita una cuenta autorizada. Con GitHub CLI autenticado, Git y Git LFS instalados, las siguientes órdenes inicializan LFS únicamente en la copia local.

~~~bash
gh repo clone aurasofia/mesa-2005-electrodinamica
cd mesa-2005-electrodinamica
git lfs install --local
git lfs pull
python3 herramientas/verificar.py
~~~

Git LFS conserva cinco archivos sin alterar su contenido.

| Ubicación | Contenido |
|---|---|
| `reproduccion/resultados/fig2.csv` y `fig6.csv` | Mapas completos de campo y transmisión |
| `reconstruccion_3d/datos/campos.npz` | Campos y parámetros complejos en coordenadas cilíndricas |
| `reconstruccion_3d/datos/error_radial.npz` | Diferencias de fasores y de módulos |
| `reconstruccion_3d/datos/volumenes_xyz.npz` | Cubos de módulos en el orden ζ, y, x |

La verificación lee los archivos reales, detecta punteros de LFS y comprueba las dos listas de sumas SHA-256. Los códigos pueden recalcular los resultados sin descargar los conjuntos de datos precomputados.

### Entorno de cálculo verificado

| Componente | Versión | Uso |
|---|---|---|
| Python | 3.9.6 | Cálculo, pruebas e informes |
| NumPy / SciPy | 2.0.2 / 1.13.1 | Fasores, álgebra lineal, cuadratura y optimización |
| Matplotlib / Pillow | 3.9.4 / 11.3.0 | Figuras, composición y lectura de imágenes |
| pypdf | 6.21.4 | Integración de láminas, marcadores y composición de informes |
| Node.js | 24.22.3 | Renderizado de cuatro láminas 3D y pruebas del motor |
| Git LFS | 3.8.1 | Transferencia de cinco archivos de datos |

La comprobación del repositorio se hizo en macOS arm64. Para replicar el entorno usa [requirements-lock.txt](requirements-lock.txt) con la versión de referencia de Python. [requirements.txt](requirements.txt) fija las bibliotecas directas. Las listas dentro de cada etapa conservan los rangos de compatibilidad originales.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements-lock.txt
python3 -m pip check
node --version
~~~

## Reproducir las simulaciones

Ejecuta estas órdenes desde la raíz con el entorno activo. Cada corrida genera nuevos archivos dentro de la carpeta local de trabajo excluida de Git. La opción de destino evita sobrescribir las figuras y los datos de referencia.

### Pruebas automatizadas

~~~bash
(cd reproduccion && python3 -m unittest discover -s tests -v)
(cd reconstruccion_3d && python3 -m unittest discover -s tests -v)
node reconstruccion_3d/tests/test_motor.js
~~~

Las dos baterías contienen 16 y 10 pruebas de Python. La tercera orden comprueba la lectura de las matrices incluidas en el HTML y el renderizado de cortes, proyecciones, volúmenes e isosuperficies.

### Cálculo rápido

~~~bash
python3 reproduccion/ejecutar_todo.py --rapido --destino corridas/rapida/reproduccion
python3 reconstruccion_3d/ejecutar_3d.py --rapido --destino corridas/rapida/reconstruccion_3d
~~~

La malla reducida emplea 1024 elementos y 2048 para la reacción propia. Permite comprobar las rutas de ejecución con un coste menor. Para generar el visor sin Node.js se puede añadir la opción `--sin-laminas` a la segunda orden. Quedarán pendientes las figuras 09, 10, 11 y 13, necesarias para componer el informe 3D.

### Cálculo completo y verificación

~~~bash
python3 reproduccion/ejecutar_todo.py --destino corridas/completa/reproduccion
python3 reconstruccion_3d/ejecutar_3d.py --destino corridas/completa/reconstruccion_3d
python3 reconstruccion_3d/informe.py --destino corridas/completa/reconstruccion_3d
python3 herramientas/verificar.py --corrida corridas/completa
~~~

El caso principal usa 4096 elementos y 696 nodos espectrales. El cálculo de la reacción propia emplea 8192 elementos y 1560 nodos. Para ubicar el máximo se evalúa la respuesta continua de la red y se refinan los cruces de media amplitud. Los cubos que se visualizan tienen un muestreo más grueso que los fasores originales.

La herramienta de verificación comprueba 162 archivos de referencia, las nueve copias del núcleo y, al pasar `--corrida`, los 35 archivos CSV, JSON y NPZ de los dos cálculos. Esta comparación es estricta. Si cambian el procesador, el entorno o las bibliotecas pueden variar los últimos dígitos o la compresión interna de los NPZ. Ante una discrepancia, contrasta primero las métricas numéricas, las pruebas y las tablas de convergencia. Los PDF tienen metadatos de creación y quedan fuera de la comparación entre corridas.

### Regenerar la guía, el resumen y el informe inicial

El compositor de la primera etapa busca las figuras y los módulos junto a sus fuentes editables. Las siguientes órdenes lo ejecutan dentro de la corrida completa, manteniendo intactos los documentos de referencia. Se incluyen los módulos y las pruebas porque el informe imprime el código como anexo.

~~~bash
destino=corridas/completa/reproduccion
cp -R reproduccion/documentacion reproduccion/tests "$destino/"
cp reproduccion/*.py "$destino/"
python3 "$destino/documentacion/crear_documentos.py"
python3 "$destino/documentacion/marcadores.py"
~~~

Los apartados de interpretación corresponden al caso de referencia. Si se modifican los parámetros en un estudio posterior, hay que revisar el texto que acompaña a las gráficas y los resultados redondeados de los informes.

## Procedencia, IA y límites del estudio

El proyecto se desarrolló con asistencia de Codex para las derivaciones, la implementación, la ejecución, la revisión de resultados y la documentación. La [bitácora metodológica](docs/metodologia-ia.md) distingue las decisiones de modelado, los controles ejecutados y los puntos abiertos, entre ellos la normalización de Green, la pasividad de la red mixta y la convergencia de la FFT. La comparación con las curvas impresas fue visual. Los resultados se obtuvieron por simulación y carecen de validación experimental propia.

La importación conserva los dos conjuntos originales de código, resultados y documentos académicos. Se adaptaron los enlaces de navegación y los manifiestos SHA-256 para la nueva estructura. No había un repositorio Git previo en las carpetas de partida. Los commits registran esta organización y no intentan reconstruir fechas ni atribuciones anteriores.

**Referencia principal.** F. Mesa, M. J. Freire, R. Marqués y J. D. Baena, “Three-dimensional superresolution in metamaterial slab lenses: Experiment and theory”, *Physical Review B* **72**, 235117 (2005). [DOI del artículo](https://doi.org/10.1103/PhysRevB.72.235117) · [Entrada BibTeX](docs/referencias.bib).

La publicación editorial y sus capturas quedan fuera de este repositorio. Las figuras incluidas proceden del montaje definido matemáticamente y de los cálculos del proyecto.
