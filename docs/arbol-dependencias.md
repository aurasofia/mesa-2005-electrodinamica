# Árbol de dependencias y flujo del cálculo

Las dos etapas se ejecutan por separado. [La reproducción](../reproduccion/ejecutar_todo.py) calcula las figuras del artículo y [la reconstrucción 3D](../reconstruccion_3d/ejecutar_3d.py) vuelve a resolver la placa usando su propia copia del núcleo. Se puede iniciar cualquiera de las dos sin disponer de los resultados de la otra.

Las rutas de esta guía parten de la raíz del repositorio. En los árboles, una rama indica qué módulo importa el archivo superior. Las flechas indican qué datos o archivos produce una operación. Se agrupan las dependencias repetidas para que el recorrido sea legible.

## Núcleo físico compartido

Los nueve archivos siguientes aparecen en [reproduccion/](../reproduccion/) y en [reconstruccion_3d/nucleo/](../reconstruccion_3d/nucleo/). Las copias originales son idénticas byte por byte. Son archivos independientes. Si se cambia una constante o un algoritmo en una carpeta, la otra conserva su versión.

| Módulo | Importaciones internas directas | Responsabilidad |
|---|---|---|
| `parametros.py` | Ninguna | Fija frecuencia, geometría, materiales, cargas y convención de la raíz longitudinal saliente. |
| `fem_espectral.py` | `parametros` | Ensambla y resuelve el sistema tridiagonal de Galerkin para cada número de onda transversal. |
| `inductancias.py` | `parametros` | Calcula la inductancia de hilo delgado, la integral regularizada y la corrección por retardo en vacío. |
| `espectro_angular.py` | `parametros`, `fem_espectral`, `inductancias` | Construye la cuadratura radial y los factores de disco. Convierte las trazas eléctricas en campo, flujo y reacción propia. |
| `sistema_dos_puertos.py` | Ninguna | Resuelve corrientes, voltajes y ondas de puerto a partir de las impedancias. |
| `simulaciones.py` | `parametros`, `inductancias`, `sistema_dos_puertos`, `datos` | Forma las impedancias, evalúa las redes y localiza máximos. Importa `datos` dentro de `barridos`. |
| `datos.py` | Ninguna | Escribe tablas y calcula la diferencia relativa global entre arreglos. |
| `fdfd_espectral.py` | `parametros`, `fem_espectral` | Proporciona una discretización conservativa alternativa que reutiliza las fronteras y el solucionador de bandas. |
| `green_referencia.py` | `parametros` | Calcula la respuesta analítica independiente para comparar con la discretización. |

En la primera etapa Python encuentra estos módulos junto al programa de entrada. En la segunda, `reconstruir.py`, `convergencia.py` y `espectro_util.py` anteponen la carpeta local `nucleo/` a la ruta de búsqueda. Los nombres de importación son iguales en las dos etapas. Si se trabaja desde un cuaderno, conviene usar procesos independientes para evitar que Python reutilice una copia ya cargada.

### Qué se transmite entre funciones

1. `espectro_angular.calcular` genera nodos y pesos de integración. Para cada número de onda lateral, `fem_espectral.espectro` llama a `resolver_modo`, que construye los elementos lineales, ensambla la matriz y obtiene el campo eléctrico nodal para incidencia unitaria.
2. Las trazas de los extremos dan la transmisión eléctrica `T` y la reflexión `B`. El objeto `Modos` guarda ambas junto con los nodos, la componente axial en vacío y los pesos. Aquí `B` designa una amplitud de reflexión.
3. `Modos.evaluar` combina estas amplitudes con la corriente de la espira y la propagación exterior. Sin radio receptor devuelve el campo magnético longitudinal en A/m para 1 A. Al pasar `r2` incluye el disco receptor y la permeabilidad del vacío para obtener la inductancia mutua compleja en H.
4. `simulaciones.red` convierte las inductancias en impedancias y llama a `sistema_dos_puertos.resolver`. La onda incidente de 1 √W en el puerto 1 fija la escala de la medición. La salida incluye el coeficiente de transmisión y la corriente inducida. Esta operación separa el campo impuesto por la fuente de la señal obtenida con el receptor conectado.

## Etapa 1 · Reproducción

~~~text
reproduccion/ejecutar_todo.py
├── figuras45.py
│   ├── optimizacion.py
│   │   └── sistema_dos_puertos.py
│   └── sistema_dos_puertos.py
├── espectro_angular.py           → modos principales y de banda ampliada
├── simulaciones.py               → barridos de posición y carga
├── validacion.py
│   ├── fft_control.py
│   │   └── parametros, espectro_angular, datos
│   ├── fem_espectral, fdfd_espectral, green_referencia
│   └── parametros, espectro_angular, inductancias, simulaciones, datos
└── graficas.py
    └── figuras45, parametros, simulaciones
~~~

**Entrada.** [parametros.py](../reproduccion/parametros.py) contiene las constantes físicas. El programa principal elige las resoluciones. El artículo y la tabla documental de parámetros sirven para consulta. El programa toma los valores del código y genera las matrices en memoria.

| Operación | Datos que utiliza | Archivos que escribe en la raíz de salida |
|---|---|---|
| `figuras45.ejecutar` | Reactancias normalizadas y red ideal. La búsqueda numérica utiliza repetidamente esa red. | `resultados/fig4.csv`, `resultados/fig5.csv` y las figuras 4 y 5 en `figuras/`. |
| `espectro_angular.calcular` | Geometría, material, número de elementos, orden de cuadratura y corte. | Devuelve en memoria los objetos `a` y `extra`. La banda ampliada permite tratar la reflexión próxima a la placa. |
| `simulaciones.barridos` | Ambos espectros, posiciones y resistencias. | En `resultados/` guarda `fig2.csv`, `fig3.csv`, `fig6.csv`, `fig7.csv`, `eje.csv`, `transversal.csv` y `maximos.csv`. |
| `validacion.estudio` y `fft_control.verificar_fft` | Modos FEM y cálculos independientes. | En `resultados/` guardan `modos.csv`, `malla.csv`, `cuadratura.csv`, `corte.csv`, `muestreo_mapa.csv`, `green_3.csv`, `espectro.csv`, `fft.csv` y `fft_perfil.csv`. |
| `ejecutar_todo.main` y `graficas` | Indicadores, matrices y series devueltos por las llamadas anteriores. | `resultados/metricas.json` y el resto de las figuras en PNG y PDF dentro de `figuras/`. |

Las figuras 4 y 5 se obtienen antes de resolver Maxwell. En las figuras 6 y 7 el espectro FEM determina el flujo. La red reactiva usa la parte real de la mutua. La mixta mantiene la mutua compleja con propias estáticas y la dinámica incorpora el retardo y la reflexión en las propias. La función de Green, FDFD y la FFT intervienen en los cálculos de contraste.

### Composición de documentos

[crear_documentos.py](../reproduccion/documentacion/crear_documentos.py) se ejecuta aparte. Lee los Markdown numerados de `reproduccion/documentacion/`, los PNG de `reproduccion/figuras/` y los módulos y pruebas de Python que transcribe en el anexo. Escribe los tres PDF en `reproduccion/documentacion/`. El texto numérico de los Markdown se conserva al componer.

~~~text
documentacion/01…09_*.md + figuras/*.png + código del anexo
└── documentacion/crear_documentos.py
    ├── Guia_completa_metodos_numericos_Mesa_2005.pdf
    ├── Informe_Mesa_2005.pdf
    └── Resumen_equipo.pdf
~~~

El programa opcional `documentacion/marcadores.py` lee y actualiza la guía y el informe para añadir navegación interna.

## Etapa 2 · Reconstrucción tridimensional

~~~text
reconstruccion_3d/ejecutar_3d.py
├── reconstruir.py
│   └── nucleo/ → parametros, espectro_angular, inductancias, simulaciones
├── fidelidad.py
│   ├── reconstruir.py
│   └── nucleo/espectro_angular.py
├── resolucion.py
├── localizacion.py
│   └── cortes.py
├── convergencia.py
│   └── nucleo/ → parametros, espectro_angular, green_referencia,
│                 simulaciones, datos
├── espectro_util.py
│   └── nucleo/ → parametros, fem_espectral
├── cortes.py
├── volumen.py
│   └── reconstruir.py
└── nucleo/ → inductancias, parametros
~~~

**Entrada.** [reconstruir.calcular_campos](../reconstruccion_3d/reconstruir.py) parte de los parámetros locales y genera de nuevo los espectros. En esta etapa `fdfd_espectral.py` está disponible en el núcleo, pero queda fuera del recorrido de `ejecutar_3d.py`. El módulo `green_referencia` se usa desde `convergencia.py`.

La fuente aislada se integra a lo largo de la espira mediante `anillo`. La imagen y el control sin lente se reconstruyen en posiciones comunes. Para la fuente se usa z = ζ y para el detector z = 8 mm + ζ. La inversión de Hankel obtiene las componentes longitudinal y radial. La simetría circular permite evaluar cualquier punto cartesiano a partir de su radio y su ángulo.

### Datos y figuras

La función principal recibe un diccionario `d` de campos y señales y el espectro base `a`. La mayoría de los módulos consume esos objetos en memoria. El siguiente cuadro distingue las copias guardadas de las lecturas posteriores.

| Productor | Entradas | Salidas dentro de `datos/` y números de figura |
|---|---|---|
| `ejecutar_3d` y `reconstruir.guardar_xyz` | `d` | `campos.npz` conserva fasores en orden (ζ, ρ). `volumenes_xyz.npz` contiene módulos en orden (ζ, y, x). |
| `fidelidad` | `d`, `a` y la espira libre | `fidelidad.csv`, `errores_por_plano.csv`, `error_radial.npz`, `sensibilidad_radio.csv`, `convergencia_integral.csv`, `convergencia_fuente.csv`, `divergencia.csv`. Figuras 05 y 07. |
| `resolucion.analizar` | Perfiles de amplitud de `d` | `perfiles.csv`, `anchos.csv` y `convergencia_anchos.csv`. |
| `ejecutar_3d.cresta` | Mutua, señal reactiva e inductancia propia | `cresta_reactiva.csv`. Localiza los cruces de la condición de adaptación en la solución existente. |
| `convergencia.estudiar` | Nuevos cálculos del núcleo y referencia modal | `convergencia.csv` y figura 06. |
| `espectro_util.diagnostico` | `a` y soluciones modales adicionales | `espectro_util.csv` y figura 08. |
| `ejecutar_3d.ejecutar` | Indicadores devueltos por los módulos anteriores | `resumen.json`. |
| `cortes.graficar` y `localizacion.localizacion` | `d`, indicadores en memoria y, para la figura 12, lectura de `cresta_reactiva.csv` | Figuras 01–04 y 12 en `figuras/`. |

### Dependencias del visor y del informe

[volumen.py](../reconstruccion_3d/volumen.py) prepara las magnitudes directamente desde `d`. La rama interactiva empaqueta los datos y el motor en el propio HTML. La rama de imágenes fijas usa el mismo motor con Node.js y se puede omitir con `--sin-laminas`.

~~~text
volumen.html(d)
├── visor/plantilla.html + visor/motor.js + módulos submuestreados
└── → Mesa_3D_interactivo.html

volumen.laminas(d)
├── → archivos temporales de magnitudes y trabajo.json
├── visor/placas.js → visor/motor.js → imágenes RGBA temporales
└── volumen.lamina → figuras/09, 10, 11 y 13 en PNG y PDF
~~~

[informe.py](../reconstruccion_3d/informe.py) se ejecuta aparte sobre una corrida completa. Lee `datos/resumen.json`, `datos/convergencia_integral.csv`, `datos/divergencia.csv` y los trece PDF numerados de `figuras/`. Escribe `Informe_3D_Mesa.pdf` en la misma raíz de salida. Si se omiten las láminas en una carpeta nueva, faltarán cuatro entradas para la composición del informe.

## Cómo se elige la raíz de salida

| Programa | Predeterminada | Con `--rapido` | Con `--destino RUTA` |
|---|---|---|---|
| `reproduccion/ejecutar_todo.py` | `reproduccion/` | `reproduccion/rapido/` | `RUTA/` con `resultados/` y `figuras/` |
| `reconstruccion_3d/ejecutar_3d.py` | `reconstruccion_3d/` | `reconstruccion_3d/rapido/` | `RUTA/` con `datos/`, `figuras/` y el HTML |

Una ruta explícita tiene prioridad sobre la carpeta automática de modo rápido. Una ruta relativa se interpreta desde el directorio donde se invoca Python. Conviene elegir carpetas diferentes para cada etapa. El compositor 3D admite `--destino RUTA`. El compositor de la primera etapa busca sus entradas junto al proyecto original.
