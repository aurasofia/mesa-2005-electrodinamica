# Lente plana de Mesa · Electrodinámica II

Reproducción computacional de las figuras 4 a 7 de F. Mesa, M. J. Freire, R. Marqués y J. D. Baena, [Physical Review B 72, 235117 (2005)](https://doi.org/10.1103/PhysRevB.72.235117). El artículo se identifica por su DOI y se excluye de esta distribución. Se trabaja con las espiras de la figura 1 y una placa transversalmente infinita a 3 GHz.

## Si dispones de diez minutos

1. Abre el [resumen de dos páginas](documentacion/Resumen_equipo.pdf). Identifica qué cambia entre mantener 1 A en la fuente y enviar 1 W al puerto.
2. Mira [la figura 6 ampliada](figuras/detalle6.png) y [las curvas de carga](figuras/fig7.png). La posición axial de máxima transmisión del modelo reactivo es 7,830 mm con R = 0 Ω. La imagen ideal está a 8 mm. En el mapa ideal hay una cresta de posiciones adaptadas.
3. Consulta [las tres redes](figuras/pasividad.png). La mixta contradice la pasividad. La dinámica reduce el máximo axial a −4,84 dB con R = 0 Ω.
4. Para la exposición, usa las páginas 57 a 69 de la [guía](documentacion/Guia_completa_metodos_numericos_Mesa_2005.pdf). El [informe](documentacion/Informe_Mesa_2005.pdf) incluye el código como anexo. Los textos editables de metodología y de validación están en [09_informe.md](documentacion/09_informe.md) y [06_validacion.md](documentacion/06_validacion.md).

## Ejecutar en macOS o Linux

Los resultados definitivos están incluidos. Los mapas fig2.csv y fig6.csv se distribuyen mediante Git LFS. La [guía del repositorio](../README.md) detalla la descarga y las versiones. Abre una terminal en la carpeta que contiene este archivo. Si ya están disponibles NumPy, SciPy y Matplotlib, basta con ejecutar las órdenes del segundo bloque. En el equipo de la ejecución se usaron Python 3.9.6, NumPy 2.0.2, SciPy 1.13.1 y Matplotlib 3.9.4, sin cambios en la instalación global.

En un equipo nuevo, usa un ambiente local. La instalación inicial puede requerir internet. El cálculo funciona sin conexión.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
~~~

~~~bash
python3 ejecutar_todo.py --rapido
python3 -m unittest discover -s tests -v
python3 ejecutar_todo.py
~~~

El modo rápido escribe en una subcarpeta propia llamada **rapido**. Genera los gráficos y controles con mallas reducidas. La ejecución normal vuelve a escribir las figuras y los datos calculados en **figuras** y **resultados**. Para mantener intactas las salidas suministradas, ejecuta la orden siguiente en lugar de la última del bloque.

~~~bash
python3 ejecutar_todo.py --destino otra_corrida
~~~

La salida **resultados/pruebas.txt** registra las pruebas de la entrega. Si quieres actualizar ese registro, usa la orden siguiente.

~~~bash
python3 -m unittest discover -s tests -v > resultados/pruebas.txt 2>&1
~~~

La simulación utiliza el backend Agg de Matplotlib. No abre ventanas. Los formatos CSV emplean coma como separador y punto decimal. Pequeñas diferencias en las últimas cifras, especialmente en el óptimo plano de la figura 5, dependen de la versión del solucionador y del redondeo.

## Cómo interpretar los archivos

| Pregunta | Módulos o archivos |
|---|---|
| ¿Qué se tomó del artículo y qué se eligió? | [Tabla de parámetros y procedencia](documentacion/parametros.csv) y parametros.py |
| ¿Cómo se calculan las figuras 4 y 5? | sistema_dos_puertos.py resuelve tensiones, corrientes y ondas. optimizacion.py refina el máximo. figuras45.py compara con (5). |
| ¿Dónde se resuelve Maxwell? | fem_espectral.py ensambla el sistema complejo P1 y resuelve sus tres bandas. La opción disperso=True emplea CSC. fdfd_espectral.py implementa el segundo método. |
| ¿Dónde se incluye el área de las espiras? | espectro_angular.py evalúa las transformadas del disco y los pesos de Hankel. inductancias.py trata la sección del hilo y el retardo. |
| ¿Cómo se obtiene la transmisión? | simulaciones.py aplica cada cierre de impedancias y resuelve la red. graficas.py exporta los datos visuales sin recortar los módulos. |
| ¿Dónde se usa la referencia? | validacion.py importa green_referencia.py para cotejos. fft_control.py contrasta la inversa cartesiana. datos.py escribe tablas y define el error global. |
| ¿Qué puedo compartir? | En [figuras](figuras) hay 14 gráficos en PNG a 300 ppp y PDF vectorial. En [documentacion](documentacion) están los PDF, Markdown editable y la carpeta [Obsidian](documentacion/Obsidian). |

La figura 4 es una red algebraica, la 5 es optimización, y la 6 y la 7 incorporan Maxwell por Galerkin, integración compleja y resolución de puertos. El detector explora x entre −50 y 50 mm a y = 0 y z/d entre 1,6 y 2,8. El cálculo de M integra el flujo en el área completa. La respuesta principal sale de 4096 elementos en la placa, 696 modos espectrales y 1033 × 481 posiciones. El término reflejado cerca de la salida requiere mayor banda. Para ese control se usan 8192 elementos y 1560 modos. El modo rápido usa 1024 y 2048 elementos respectivamente.

## Datos que conviene consultar

- [metricas.json](resultados/metricas.json) contiene los indicadores de la corrida completa. [maximos.csv](resultados/maximos.csv) recoge los 15 máximos axiales de los tres modelos, la condición de borde y la corriente RMS. El valor 1 en borde indica el extremo del intervalo.
- fig2.csv y fig6.csv contienen los mapas rectangulares completos, con x en mm y z/d. El paso transversal varía por tramos. En cada bloque de altura fija, x aumenta. Para reconstruir el mapa usa las coordenadas guardadas. fig3.csv contiene el perfil directo de la fuente y también el total con reflexión.
- fig4.csv y fig5.csv incluyen la evaluación de control y los errores del sistema de puertos. fig7.csv conserva las corrientes, la mutua usada, las amplitudes de transmisión, la potencia absorbida y los autovalores por posición. eje.csv conserva M compleja aun cuando la red utiliza solo su parte real. transversal.csv compara el corte ideal con el del pico axial.
- espectro.csv contiene trazas FEM y de referencia. En la columna de absorbancia los valores nan identifican modos evanescentes a los que no se aplica el balance propagante. green_3.csv registra la forma impresa, la conversión y la referencia de Maxwell.
- modos.csv, malla.csv, cuadratura.csv, corte.csv, muestreo_mapa.csv, fft.csv y fft_perfil.csv separan los controles físicos de los de integración y muestreo. Para una cantidad compleja Q, el error global es el máximo de la diferencia en módulo dividido por el máximo del módulo de la referencia, en los mismos puntos. Los errores por modo se calculan individualmente.

## Resultados y advertencias

| R adicional (Ω) | z/d axial reactivo | S₂₁ máximo (dB) | Ubicación |
|---|---|---|---|
| 0 | 1,957382 | 0,00 | Interior |
| 100 | 1,946372 | −5,95 | Interior |
| 500 | 1,865414 | −14,49 | Interior |
| 1000 | 1,788967 | −18,34 | Interior |
| 5000 | 1,600000 | −26,22 | Extremo inferior |

**Referencia de Green.** La expresión literal de (3), con β₀ = p₀, β = p y μ = μ₀m, presenta una discrepancia dimensional y de fase si se usa directamente en (2) con la fuente (1). La identidad algebraica deducida de Maxwell es G(z) = iωμ₀²m G_impresa(−z). Se comprueban el vacío y la radiación saliente. El artículo no explicita esta conversión. La página 17 de la guía desarrolla los pasos. El módulo de referencia nunca genera las figuras electromagnéticas principales.

**Red reactiva.** Las figuras 6 y 7 principales conservan la parte reactiva de la impedancia mutua, −iω Re M, con L estática. M se obtiene y conserva compleja antes de hacer esta aproximación. La lente pierde energía en la ecuación de campo, mientras esta reducción idealiza la disipación de las antenas y del conjunto. La unidad de transmisión es la predicción de ese cierre ideal.

**Red mixta.** Incluir M compleja con diagonales puramente reactivas a R = 0 da +0,333 dB sobre el eje. Es una red artificialmente activa. Se guarda para diagnóstico. No se limita |S₂₁| a uno.

**Red dinámica.** Añade el retardo en vacío y el campo reflejado de cada espira en sus impedancias propias. En el mapa sin carga, el menor autovalor de la parte hermítica de Z es 1,806 Ω y la salida total no excede 0,967 W por vatio incidente. La predicción axial sin carga es 7,871 mm y −4,84 dB. Esta variante sigue suponiendo espiras uniformes, sustrato infinito, medio efectivo local y conductores sin pérdida óhmica. No es una calibración experimental.

**Evidencia.** Se ejecutaron 16 pruebas, seis mallas, controles de vacío, reciprocidad, disipación, flujo y convergencia. El error global en M fue 3,28 × 10⁻⁵ frente a la referencia a igual cuadratura en 30 posiciones de control. La FFT auxiliar no convergió de manera monótona cerca de la incidencia rasante. Las figuras originales se compararon visualmente sin digitalización. No se estimó incertidumbre del dispositivo real. La figura 9 del artículo pertenece a otra realización experimental.

## Regenerar el material editable

Los archivos numerados de **documentacion** son la fuente de la guía y el informe. Cada título de nivel uno inicia un folio. La composición local usa MathText, las figuras PNG generadas y fuentes de Matplotlib. El compilador Tectonic disponible no disponía del paquete de LaTeX en caché. No se necesita LaTeX para abrir ni regenerar estos PDF.

~~~bash
python3 documentacion/crear_documentos.py
~~~

Para volver a añadir marcadores laterales se puede instalar **pypdf** dentro del entorno local y ejecutar **python3 documentacion/marcadores.py**. Es opcional y no interviene en el cálculo. Al cambiar parámetros, revisa las cifras y el análisis en los textos antes de componer. El anexo toma automáticamente el código actual. Para adaptar el proyecto a una lente distinta conviene revisar también las distancias, las reglas de integración y las pruebas específicas de este caso.
