# Metodología, uso de inteligencia artificial y validación

La pregunta que conecta ambas etapas es si una lente plana reproduce el campo de una espira en un volumen o permite localizarla por la potencia que recibe otra espira. Para distinguir los dos fenómenos, el proyecto calcula por separado el campo de una fuente de corriente fija y la transmisión entre dos puertos acoplados.

## Procedencia y contribuciones

La referencia principal es F. Mesa, M. J. Freire, R. Marqués y J. D. Baena, [*Three-dimensional superresolution in metamaterial slab lenses: Experiment and theory*](https://doi.org/10.1103/PhysRevB.72.235117), *Physical Review B* **72**, 235117 (2005). El trabajo parte del artículo facilitado para el proyecto. La [tabla de parámetros](../reproduccion/documentacion/parametros.csv) distingue los datos publicados de las constantes, las magnitudes derivadas y las elecciones numéricas.

El encargo académico fijó la pregunta, la referencia, las figuras y el requisito de una discretización variacional con controles independientes. **La asistencia de IA mediante Codex abarcó la derivación matemática, la escritura y depuración del código, la ejecución de simulaciones, el diseño de pruebas, la interpretación de los resultados y la preparación de textos, gráficas y del visor**. Las comprobaciones descritas aquí son numéricas. Una revisión académica independiente debe examinar también las hipótesis y las derivaciones.

Las tablas de resultados proceden de cálculos ejecutados. Las gráficas se trazaron a partir de los datos numéricos. No se digitalizaron las curvas de Mesa ni se realizaron mediciones de laboratorio. La comparación con las figuras impresas es visual. Los errores cuantitativos que siguen se refieren a controles del modelo o a diferencias entre campos calculados.

## Cómo se contrastaron las propuestas de la IA

### 1. Separar física, cálculo numérico y optimización

En [reproduccion/](../reproduccion/) se identificaron las espiras y la placa de la figura 1, los parámetros del pie de la figura 2 y las cargas de la figura 7. El cálculo usa 3 GHz, una placa de 4 mm, espiras de radio 5 mm y el plano imagen ideal en z = 8 mm. La convención temporal es $e^{-i\omega t}$. En las figuras 4 y 5, $x$ e $y$ representan las magnitudes de las reactancias propia y mutua normalizadas por 50 Ω.

| Pregunta | Procedimiento ejecutado | Contraste |
|---|---|---|
| ¿Cuánta señal llega al puerto 2 en la figura 4? | Resolución compleja de tensiones, corrientes y ondas incidentes y salientes. | Ecuación (5) y balance de potencia de la red ideal. |
| ¿Dónde se maximiza la señal en la figura 5? | Barrido inicial y búsqueda escalar acotada. | Condición analítica $y=\sqrt{1+x^2}$ comprobada tras optimizar. |
| ¿Qué produce la placa en las figuras 6 y 7? | Ecuación de Maxwell para la polarización eléctrica transversal (TE) por elementos finitos lineales en z para cada número de onda transversal, cuadratura radial y flujo sobre todo el receptor. | Vacío, diferencias finitas conservativas, solución espectral de referencia y cuadratura espacial del disco. |
| ¿Qué información se conserva en tres dimensiones? | Reconstrucción cilíndrica de los fasores y evaluación en coordenadas cartesianas. | Integral de la espira aislada, control sin lente, divergencia y errores por regiones. |

La extensión en [reconstruccion_3d/](../reconstruccion_3d/) reutiliza nueve módulos de la primera etapa en [nucleo/](../reconstruccion_3d/nucleo/). Ambas etapas comparten la solución modal. El acuerdo entre ellas comprueba la coherencia interna. La comparación con integrales de corriente en vacío permite detectar errores que ambas podrían compartir.

### 2. Investigar discrepancias físicas

**Normalización de la ecuación (3).** Con las ramas salientes y las unidades de corriente empleadas, la transcripción literal presenta una discrepancia de fase y dimensiones. En [green_referencia.py](../reproduccion/green_referencia.py) se mantienen separadas la transcripción y la expresión derivada de Maxwell. Con $m=\mu_r$, la relación algebraica es

$$
G_{\mathrm{Maxwell}}(z)=i\omega\mu_0^2 m\,G_{\mathrm{impresa}}(-z).
$$

El cambio de argumento es una sustitución algebraica. La posición física del detector sigue siendo positiva. El límite en vacío permite comprobar el decaimiento evanescente. El artículo no explicita la [conversión comprobada en cinco modos](../reproduccion/resultados/green_3.csv). El acuerdo algebraico por sí solo tampoco valida la implementación por elementos finitos (FEM), que obtiene la transmisión resolviendo [el sistema discretizado](../reproduccion/fem_espectral.py).

**Pasividad.** Se mantuvo la inductancia mutua compleja al integrar el campo. Al combinarla con autoimpedancias puramente reactivas, la red mixta llegó a entregar 1,083 W por cada vatio incidente en el mapa sin carga. Se conservó esta discrepancia sin recortar la señal. El [modelo de puertos](../reproduccion/simulaciones.py) permite distinguir tres decisiones.

- La red reactiva ideal emplea la parte real de la mutua y autoinductancias estáticas.
- La red mixta conserva la mutua compleja con esas mismas diagonales. Su actividad artificial impide interpretarla como un dispositivo pasivo.
- La red dinámica agrega retardo y reflexión propios. En el mismo mapa, la potencia saliente máxima fue 0,966 W y el menor autovalor de la parte hermítica de la impedancia fue 1,806 Ω.

### 3. Medir el error antes de interpretar figuras

Los resultados siguientes corresponden a las ejecuciones completas. Ambos resúmenes identifican el modo empleado con el campo `rapido`.

| Control | Resultado documentado |
|---|---|
| [Primera etapa](../reproduccion/resultados/metricas.json) | Pasaron 16 pruebas de Python. En la figura 4 el error absoluto máximo del coeficiente complejo S₂₁ frente a (5) fue 7,85 × 10⁻¹⁶. |
| [Refinamiento longitudinal](../reproduccion/resultados/malla.csv) | Se usaron seis mallas entre 256 y 8192 elementos. Con 4096 elementos y 696 modos, el error global de la mutua en 30 posiciones fue 3,28 × 10⁻⁵ frente a la referencia continua con la misma cuadratura. |
| [Control por FFT](../reproduccion/resultados/fft.csv) | El error osciló al modificar la malla cartesiana. Se conservó la integración radial para las figuras principales. |
| [Extensión tridimensional](../reconstruccion_3d/datos/resumen.json) | Pasaron 10 pruebas de Python y la comprobación del motor de visualización. Se contrastaron componentes del campo fuera del eje, máscara del conductor y anchuras. |
| [Convergencia 3D](../reconstruccion_3d/datos/convergencia.csv) | Se variaron por separado malla, orden y corte espectral. Se compararon 496 posiciones y se midieron los máximos axiales y las anchuras a media amplitud. |

Para una cantidad compleja $Q$, el error global anterior es $\max |Q-Q_{\rm ref}|/\max|Q_{\rm ref}|$. El [estudio de fidelidad](../reconstruccion_3d/datos/fidelidad.csv) responde a otra pregunta. Compara los fasores de la imagen con los de la espira aislada mediante una norma $L^2$ relativa, ponderada por el área o el volumen cilíndrico. Se excluye el interior del conductor y se conservan la ganancia, la fase y el origen de coordenadas.

## Qué puede defenderse con los datos

A 1,2 mm detrás del plano imagen ideal, el error relativo de $H_z$ frente al plano correspondiente de la fuente fue 0,0953 en un disco de 10 mm de radio. Al incluir todo el cilindro entre −1,6 y +3,2 mm respecto del plano imagen, alcanzó 3,199. La semejanza de un corte transversal convive con diferencias grandes en profundidad.

La [transmisión sin carga adicional](../reproduccion/resultados/maximos.csv) presenta un máximo axial en 7,830 mm para la red reactiva y en 7,871 mm para la dinámica. La primera admite una [cresta de puntos adaptados](../reconstruccion_3d/datos/cresta_reactiva.csv). En el intervalo de 6,4 a 11,2 mm, el campo sin detector alcanza su mayor valor axial en el extremo más cercano a la placa. **El ancho de una señal de puerto caracteriza aquí la localización de una fuente conocida.** Resolver dos fuentes próximas o recuperar una distribución desconocida requeriría otras pruebas.

El modelo supone una placa efectiva homogénea e infinita en el plano y corrientes uniformes en las espiras. El refinamiento numérico deja sin cuantificar los efectos de la microestructura, los terminales y la conductividad finita. La figura 9 del artículo corresponde a otra realización experimental.

## Cómo auditar o ampliar el trabajo

1. Identifica la hipótesis que se quiere cambiar y conserva un caso de referencia. Los archivos de entrada y las dependencias se describen en las guías de [reproducción](../reproduccion/README.md) y [reconstrucción 3D](../reconstruccion_3d/README.md).
2. En cada carpeta, con su entorno preparado, ejecuta `python3 -m unittest discover -s tests -v`. Para repetir el cálculo completo en otra carpeta usa `python3 ejecutar_todo.py --destino otra_corrida` o `python3 ejecutar_3d.py --destino otra_corrida`, según la etapa.
3. Registra versiones, parámetros, observables y diferencias respecto del caso base. Si una propuesta de IA modifica un signo, una normalización o una condición de frontera, comprueba primero sus unidades y un límite físico conocido. Conserva también los controles que fallan y explica su consecuencia antes de interpretar el cambio.

## Verificación al organizar el repositorio

La importación partió de las dos entregas locales y de sus manifiestos. Se cotejaron los 91 y 72 archivos que figuraban en las listas originales. Se excluyeron la copia editorial del artículo, sus capturas de trabajo, los paquetes ZIP duplicados, cachés y registros locales. En cada etapa se actualizó el README para que sus enlaces funcionaran en la nueva estructura y se regeneró la lista de sumas. Los otros 160 archivos de ambas entregas conservaron sus bytes originales, incluidos todos los módulos científicos y los resultados.

Se instaló el [entorno de verificación](../requirements-lock.txt) en un entorno virtual limpio en macOS arm64 y se ejecutaron estas comprobaciones.

| Comprobación | Evidencia y alcance |
|---|---|
| Código compartido | Los nueve módulos en el núcleo de la segunda etapa coincidieron con sus originales de la primera. |
| Pruebas | Pasaron las [16 pruebas iniciales](../reproduccion/resultados/pruebas.txt), las [10 de reconstrucción](../reconstruccion_3d/datos/pruebas.txt) y las [pruebas del motor gráfico](../reconstruccion_3d/datos/pruebas_motor.txt). Los archivos enlazados son los registros de las entregas originales. |
| Reejecución completa | Se repitieron ambos cálculos en directorios independientes. Los 19 archivos de datos de la primera etapa y los 16 de la segunda coincidieron byte por byte con las referencias, así como los 27 PNG y el visor HTML. |
| Documentación | Se recompusieron la guía, el resumen, el informe de la primera etapa y el informe 3D con las figuras de la nueva corrida. Los informes contienen texto interpretativo editable. Las fechas internas de creación del PDF pueden cambiar. |
| Visor | Las 12 matrices del HTML coincidieron con las calculadas desde los fasores. Se comprobó el motor mediante Node.js. La prueba interactiva en navegador quedó pendiente por el bloqueo de apertura del archivo local durante el desarrollo. |

Los comandos de [reproducción](../README.md) permiten repetir las comprobaciones. La identidad entre archivos acredita que se reprodujo la corrida en el entorno indicado. Los límites de interpretación física se evalúan con los controles independientes descritos arriba.
