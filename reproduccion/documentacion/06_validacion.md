# VII | Comprobaciones en vacío y con la lente
Se ejecutaron las 16 pruebas de resultados/pruebas.txt. Cuatro verifican la red y doce examinan las ondas, las integrales y la disipación. Las tablas de validacion.py amplían estas pruebas. Para comparar conjuntos de amplitudes complejas usamos una escala común. Así se detectan errores de fase sin dividir por un valor local casi nulo.
$$E(Q)=\frac{\max_j |Q_j-Q_j^{\mathrm{ref}}|}{\max_j|Q_j^{\mathrm{ref}}|}.$$
## Dos experimentos distintos en vacío
Una espira de 1 A genera en el eje un campo retardado que se obtiene integrando la contribución de cada tramo a la misma distancia l. El producto vectorial aporta el radio y el perímetro aporta otro factor del radio.
$$l=\sqrt{r_1^2+z^2},\qquad H_z=\frac{r_1^2}{2l^3}(1-ik_0l)e^{ik_0l}.$$
Para z/d igual a 1,6, 2 y 2,8, la inversión del espectro directo de vacío dio E = 2,80 × 10⁻¹⁶. Esta prueba evita la losa y evalúa la normalización de la integral. Al colocar vacío dentro del propio FEM con 512 elementos, el mayor error relativo puntual fue 2,72 × 10⁻⁷. Para las espiras separadas 8 mm, la mutua FEM difirió de la integral retardada de Neumann en 2,18 × 10⁻⁷ relativos.
## Flujo con la lente
Integrar μ₀Hz en el disco con 48 nodos radiales dio E = 2,11 × 10⁻¹⁵ frente al producto espectral de ambos discos. La prueba descentrada empleó 24 radios y 48 ángulos. Pasó con tolerancia relativa de 10⁻⁹.
> Las unidades encadenan las comprobaciones. El campo en A/m multiplicado por μ₀ da teslas. Integrar en m² da webers y dividir por amperios da henrios.

# VII | Ondas propagantes y evanescentes
!modos
El máximo muestreado de |T| fue 998,90 en q = 1901,83 m⁻¹. Con 4096 elementos o celdas comparamos T compleja con la solución de continuidad mediante |T/Tref − 1|.
| q (m⁻¹) | Régimen | Error FEM | Error FDFD
| 31,44 | Propagante | 2,20 × 10⁻⁹ | 2,08 × 10⁻⁹
| 500 | Evanescente | 1,99 × 10⁻⁸ | 1,94 × 10⁻⁸
| 1900 | Cerca del pico | 1,43 × 10⁻⁴ | 4,28 × 10⁻⁴
| 2400 | Tras el pico | 4,49 × 10⁻⁴ | 1,35 × 10⁻³
A 1900 m⁻¹, duplicar la malla entre 256 y 2048 dio orden 2 dentro de 0,03 para ambos métodos. El mayor error de la tabla aparece después del máximo de amplitud.
> Al convertir (3) se obtuvo un error relativo máximo de 1,11 × 10⁻¹⁵ en cinco modos de green_3.csv. La integral de Green frente al campo FEM en tres posiciones axiales dio E = 1,03 × 10⁻⁵.

# VII | Interfaces, residuo y redondeo
## Una prueba independiente de la fila de borde
La amplitud eléctrica tangencial es común por construcción en cada cara. Para comprobar la magnética usamos tres nodos de la solución y estimamos la derivada interior con una fórmula unilateral de segundo orden. En la izquierda, con h = 1/N, se compara
$$\frac{-3U_0+4U_1-U_2}{2hm}\quad\mathrm{con}\quad ip_0d(2-U_0).$$
A la derecha se invierte el orden de los índices y el signo de la derivada. La referencia exterior es i p₀ d Uₙ. Se toma la mayor discrepancia de ambas caras, escalada con el módulo de p₀d y la mayor magnitud entre 1, 2−U₀ y Uₙ. Con N = 4096 el máximo entre los seis modos fue 1,83 × 10⁻⁶. Sustituir la losa por vacío dio un error modal máximo de 2,20 × 10⁻⁶ frente a la exponencial saliente.
## Un residuo y dos formas de resolver
$$\eta=\frac{\|AU-b\|_\infty}{\|A\|_\infty\|U\|_\infty+\|b\|_\infty}.$$
El mayor residuo escalado fue 1,02 × 10⁻¹⁵. La condición estimada en norma uno alcanzó 1,14 × 10⁹. La comparación de las soluciones de banda y CSC dio una discrepancia máxima normalizada de 5,82 × 10⁻⁹. Al invertir la incidencia, las transmisiones difirieron hasta 7,33 × 10⁻¹⁰ relativos.
> En q = k₀/2 el error modal FEM aumentó de 2,20 × 10⁻⁹ a 1,33 × 10⁻⁸ entre 4096 y 8192 elementos. Es compatible con sensibilidad al redondeo. No se hizo una comparación en precisión arbitraria.

# VII | Convergencia de campo, flujo y pico
!convergencia
Los paneles superiores mantienen 696 nodos espectrales y cambian solo la discretización en z. Se comparan Hz y M con la referencia continua en 30 posiciones. La tabla usa E para las amplitudes y diferencia absoluta para la posición del máximo axial reactivo sin carga.
| N | E(Hz) | E(M) | Error en z/d
| 256 | 7,15 × 10⁻³ | 8,37 × 10⁻³ | 5,00 × 10⁻⁶
| 1024 | 4,46 × 10⁻⁴ | 5,24 × 10⁻⁴ | 5,21 × 10⁻⁷
| 4096 | 2,79 × 10⁻⁵ | 3,28 × 10⁻⁵ | 3,58 × 10⁻⁸
| 8192 | 6,97 × 10⁻⁶ | 8,19 × 10⁻⁶ | 9,08 × 10⁻⁹
La referencia dio z/d = 1,957381674. La estabilidad de esa cifra describe la red elegida. Cambiar las autoimpedancias desplaza mucho más el máximo. Las seis mallas están en malla.csv.

# VII | Cuadratura y truncamiento espectral
## Cuántos puntos necesita cada panel
Para aislar la integración mantuvimos 4096 elementos y corte s = 24. La referencia fue Gauss con 24 puntos por panel. La retícula de control usa x en 0, 1, 5, 10, 30 y 50 mm. Las alturas son 6,4, 7,2, 8, 9,2 y 11,2 mm. Los errores de la mutua en cuadratura.csv son
| Puntos por panel | Nodos totales | E(M) Gauss | E(M) punto medio
| 2 | 116 | 1,84 × 10⁻² | 3,09 × 10⁻⁴
| 4 | 232 | 8,58 × 10⁻⁵ | 7,69 × 10⁻⁵
| 8 | 464 | 4,24 × 10⁻¹⁰ | 1,92 × 10⁻⁵
| 12 | 696 | 1,27 × 10⁻¹⁰ | 8,53 × 10⁻⁶
Con pocos nodos gana el punto medio en esta comparación. Al aumentar el orden, Gauss resuelve mejor la variación dentro de cada panel. Pasar de 12 a 16 dio E(M) = 1,58 × 10⁻¹⁰. Las variaciones a esta escala ya son pequeñas frente al error espacial.
## Cuánto espectro retener
En corte.csv se mantuvieron 8192 elementos. Se comparó cada truncamiento con s = 60. Pasar de s = 8 a 24 redujo E(M) de 0,0339 a 2,72 × 10⁻¹³. El corte 24 corresponde a q máximo de 6000,33 m⁻¹. Allí E(Hz) fue 7,64 × 10⁻¹².
> A solo 0,4 mm de la cara, el error relativo de la autoinductancia compleja receptora aún era 0,0159 con corte 24 y 5,52 × 10⁻⁵ con 48. Por eso la variante dinámica usa 60. Esta comparación deja sin cuantificar la cola más allá de 60.

# VII | Resolver la cresta en el mapa
## Una prueba distinta del refinamiento FEM
Las cinco mallas siguientes reutilizan las mismas soluciones electromagnéticas. Se interpoló linealmente S₂₁ compleja del modelo reactivo entre posiciones muestreadas. Se comparó con evaluaciones directas del mismo espectro en 805 abscisas de −5 a 5 mm y 157 alturas dentro de la ventana. El error máximo normalizado mide cuánto se pierde entre muestras en esa zona.
| Nx × Nz | Paso x mínimo (mm) | Paso z/d | Pico axial | E(S₂₁)
| 101 × 61 | 1,00 | 0,0200 | 1,9600 | 0,9660
| 201 × 121 | 0,50 | 0,0100 | 1,9600 | 0,9033
| 501 × 241 | 0,20 | 0,0050 | 1,9550 | 0,6201
| 1001 × 481 | 0,10 | 0,0025 | 1,9575 | 0,2630
| 1033 × 481 | 0,01 | 0,0025 | 1,9575 | 0,00355
## Por qué concentrar puntos cerca del eje
Las dos últimas mallas encuentran la misma altura axial. La uniforme todavía pierde variaciones laterales rápidas. El mapa definitivo usa 0,01 mm hasta 2,4 mm del eje, 0,1 mm hasta 10 mm y 0,2 mm hasta 50 mm, en ambos sentidos. El error axial de muestreo frente al máximo refinado es 0,000118 en z/d.
En el mapa completo resultó cero la discrepancia numérica al comparar Hz y S₂₁ reactiva con sus imágenes bajo x → −x. La simetría procede de la geometría y de J₀, que es par.
> muestreo_mapa.csv evalúa la interpolación en la zona central. El valor 0,00355 no acota todos los errores del mapa ni la incertidumbre experimental.

# VII | Balance de energía y límites físicos
!pasividad
## En la losa
Para ondas propagantes la absorbancia 1 − |T|² − |r|² quedó entre 0,000503 y 0,499634. A q = k₀/2, con 128 elementos, el flujo perdido y la disipación integrada concordaron dentro de 10⁻⁷ relativos. Con fasores eficaces, la densidad de potencia disipada es
$$p_{\mathrm{dis}}=\omega\left[\varepsilon_0\mathrm{Im}(\varepsilon_r)|E|^2+\mu_0\mathrm{Im}(m)|H|^2\right].$$
Una evanescente aislada carece de flujo normal medio en vacío. Su amplitud puede superar uno.
## En los puertos
La gráfica recorre el eje. Los extremos del mapa sin carga fueron
| Variante | Menor autovalor resistivo (Ω) | Máxima salida (W)
| Mixta | −1,940 | 1,0833
| Dinámica | 1,806 | 0,9662
Con 1 W incidente, la variante mixta entrega potencia espuria. La dinámica cumple pasividad en las posiciones examinadas.
> A 3 GHz persisten incertidumbres por homogeneización, corriente uniforme e impedancias aproximadas. La comparación con Mesa es visual, sin digitalizar curvas ni inferir errores experimentales.

# VII | Control por Fourier bidimensional
## Una segunda inversión de las amplitudes
En z = 2d calculamos Hz y M sobre una cuadrícula cartesiana con paso de 0,5 mm. El módulo fft_control.py usa los mismos valores de T de Galerkin. Para cada pareja de índices de Fourier calcula q = √(kₓ² + kᵧ²) e interpola la amplitud compleja con splines cúbicos. El punto q = 0 aporta cero. Se conserva el disco hasta el último nodo de Gauss, sin extrapolar ni aplicar filtros.
La inversa ifft2 suma las fases en los dos ejes. Su división por N² exige además dividir por el área de una celda espacial. No interviene J₀ en esta suma. Sí se conserva la forma circular de las espiras representada por D₁ y D₂.
| N por eje | Caja (mm) | Δk (m⁻¹) | E(Hz) | E(M)
| 128 | 64 | 98,17 | 0,00357 | 0,00557
| 256 | 128 | 49,09 | 0,00153 | 0,00238
| 512 | 256 | 24,54 | 0,00170 | 0,00264
| 768 | 384 | 16,36 | 0,00117 | 0,00182
| 1024 | 512 | 12,27 | 0,00259 | 0,00404
## Cómo interpretar el resultado
La referencia de esta tabla es Hankel en 51 puntos de x entre 0 y 25 mm con y = 0. La concordancia de la escala comprueba la normalización de Fourier. Los errores incluyen interpolación, periodicidad y muestreo de una banda estrecha cerca del círculo rasante. La distancia de los nodos a ese círculo cambia con la caja. No se observa convergencia monótona.
> La FFT comparte la respuesta de la losa y sirve para contrastar la inversión. Las figuras 2, 3, 6 y 7 proceden de cuadratura radial. Los resultados están en fft.csv y fft_perfil.csv.
