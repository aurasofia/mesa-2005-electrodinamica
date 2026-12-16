# III | La fuente vista desde la lente
## Reducir el dominio sin poner paredes
Para cada q, el vacío a izquierda y derecha tiene soluciones conocidas. Podemos eliminar esos dos intervalos si en cada cara imponemos la relación exacta entre valor y derivada normal. La incógnita que queda es el campo eléctrico TE dentro de la lente. Aquí t es posición adimensional, el factor temporal ya se separó.
$$t=\frac{z-\Delta}{d},\quad P=p_0d,\quad a=\frac{1}{m},\quad c=\frac{(qd)^2}{m}-(k_0d)^2\varepsilon_r.$$
Aquí c denota el coeficiente de la ecuación. Escribimos la amplitud incidente U de la parte II con el subíndice «inc». Desde ahora u representa el campo dividido por esa amplitud. Al multiplicar la ecuación por el cuadrado del espesor resulta
$$U_{\mathrm{inc}}=\frac{i\omega\mu_0 q I D_{r_1}(q)}{2p_0}e^{ip_0\Delta},\quad u=\frac{\widetilde E_s}{U_{\mathrm{inc}}},\quad -(au')'+cu=0.$$
## La derivada apunta hacia afuera
A la izquierda se suman la onda incidente unitaria y la reflejada de amplitud r. A la derecha solo queda la transmitida. En las caras, u y su derivada ponderada por a son continuas si se usa la misma orientación en ambos medios.
$$u_{\rm izq}=e^{iPt}+r e^{-iPt},\qquad u_{\rm der}=T e^{iP(t-1)}.$$
En t igual a cero, la normal es negativa. La derivada exterior da −iP(1−r). Sustituir r por u(0)−1 introduce la fuente en la frontera. A la derecha la normal es positiva.
$$-au'(0)=iPu(0)-2iP,\qquad au'(1)=iPu(1).$$
> Se resuelve directamente para incidencia unitaria. En los ceros de la incidencia el aporte físico es cero y se evita dividir por él. El caso rasante se trata mediante la cuadratura.

# III | De la ecuación fuerte a la débil
## Qué significa probar una ecuación
La formulación fuerte exige que la ecuación diferencial se cumpla dentro de cada material y que las trazas satisfagan las condiciones en las caras. Una aproximación hecha de segmentos tiene pendientes discontinuas. Su segunda derivada ordinaria no existe en los nodos. Para trabajar con pendientes basta trasladar una derivada a otra función.
Elige una función de prueba compleja v continua con derivada de cuadrado integrable. Multiplica la ecuación por su conjugada y suma sobre la lente. El asterisco indica conjugación y la prima significa derivar en t.
$$0=\int_0^1[-(au')'+cu]v^*\,dt.$$
La identidad del producto dice que la derivada de au′v* suma dos contribuciones. Al despejar la que contiene la derivada del flujo aparece el término de borde.
$$-\int_0^1 (au')'v^*\,dt=-[au'v^*]_0^1+\int_0^1 au'(v')^*\,dt.$$
## Signos en las dos caras
Evaluar el corchete equivale a sumar los flujos exteriores multiplicados por sus respectivas pruebas. Al sustituir las dos condiciones anteriores, queda hallar u tal que para toda v admisible se cumpla
$$B(u,v)=\int_0^1[au'(v')^*+cuv^*]\,dt-iP[u(0)v^*(0)+u(1)v^*(1)],$$
$$B(u,v)=\ell(v),\qquad \ell(v)=-2iP v^*(0).$$
El espacio adecuado es H¹ del intervalo, formado por funciones de cuadrado integrable cuya derivada débil también lo es. Las pruebas pueden tener valores distintos de cero en las caras.
> Anular v en ambas caras eliminaría la excitación. Aquí el valor del campo en cada superficie es parte de la solución.

# III | Por qué el método es variacional
## Un funcional asigna un número a una función
Piensa en una cuerda fija. Para una deformación real w, integrar el cuadrado de su pendiente mide el costo de deformarla bajo tensión unitaria. Una carga real f aporta trabajo. Una variación pequeña cambia la forma de w en la dirección v, que se anula en los extremos.
$$J(w)=\frac{1}{2}\int_0^1 (w')^2\,dt-\int_0^1 fw\,dt.$$
Sustituye w por w más una cantidad pequeña η veces v. Expande el cuadrado y deriva respecto a η en cero. La condición de equilibrio exige que el término lineal desaparezca para toda variación.
$$\frac{d}{d\eta}J(w+\eta v)\vert_{\eta=0}=\int_0^1(w'v'-fv)\,dt=0.$$
## Qué cambia en la lente
La radiación introduce factores imaginarios, la permeabilidad cambia de signo y las pérdidas hacen complejos los coeficientes. B es lineal en u y antilineal en v. Su valor para v igual a u puede ser complejo. Carece de sentido ordenar energías complejas para buscar la menor.
El campo de prueba v es independiente del ensayo u. El funcional de residuo permite expresar el problema como estacionariedad respecto a ese campo. La variación en cualquier dirección w debe dar cero.
$$\mathcal{F}(u,v)=B(u,v)-\ell(v),\qquad \delta_v\mathcal{F}[w]=B(u,w)-\ell(w)=0.$$
Galerkin restringe el ensayo y la prueba al mismo espacio de dimensión finita. Al restar la ecuación discreta de la continua obtenemos la ortogonalidad del error en la forma B.
$$B(u-u_h,v_h)=0\qquad \mathrm{para\ toda}\ v_h.$$
> La ortogonalidad describe qué mide cada prueba. Por sí sola no garantiza estabilidad, unicidad ni un mínimo de energía real.

# III | Matrices de un elemento lineal
## Dos valores determinan un segmento
Divide el intervalo en N partes de longitud h igual a 1/N. El tamaño físico es d veces h. En el segmento que empieza en tⱼ introduce una coordenada local ξ entre cero y uno. Cada función de forma vale uno en su nodo y cero en el otro.
$$\xi=\frac{t-t_j}{h},\qquad N_1=1-\xi,\qquad N_2=\xi,\qquad u_h=U_jN_1+U_{j+1}N_2.$$
Los números U son complejos. Al probar con cada función de forma obtenemos dos filas. Cada columna representa la contribución de un valor nodal. Las bases son reales y sus derivadas son constantes, −1/h y 1/h.
## Integrar a mano
Multiplicar las pendientes e integrar a lo largo de h da la matriz de rigidez. Cuando las pendientes son opuestas aparece un signo negativo. Los índices locales i y j toman los valores 1 y 2.
$$K_{11}=K_{22}=a/h,\qquad K_{12}=K_{21}=-a/h.$$
La matriz de masa procede del producto de las funciones mismas. Cambiar a ξ aporta el factor h. Las integrales diagonales coinciden por simetría y la cruzada vale la mitad.
$$\int_0^1\xi^2 d\xi=\frac{1}{3},\qquad \int_0^1\xi(1-\xi)d\xi=\frac{1}{2}-\frac{1}{3}=\frac{1}{6}.$$
$$M_{11}=M_{22}=ch/3,\qquad M_{12}=M_{21}=ch/6.$$
Suma K y M. En cada nodo interior confluyen dos entradas diagonales y en cada extremo una. Solo los nodos contiguos comparten un segmento. Esta localidad explica las tres diagonales de la matriz global.
> «Masa» nombra una matriz de integrales de bases. En esta página M incluye el coeficiente c y no representa la inductancia mutua.

# III | Ejemplo resuelto con dos elementos
## Una onda evanescente en vacío
Sustituye la lente por vacío y escoge q de manera que P sea i. Esto exige que (qd)² sea (k₀d)² más uno. Resultan a y c iguales a uno. Usa dos segmentos de longitud h igual a 1/2 con nodos 0, 1 y 2. Las condiciones de radiación añaden uno a cada diagonal exterior y la fuente izquierda vale dos.
La entrada diagonal de cada elemento vale 2 más 1/6 y la entrada cruzada vale −2 más 1/12. Por tanto, el nodo central recibe dos veces 13/6. Multiplicar todas las filas por 12 elimina los denominadores.
$$38U_0-23U_1=24,\qquad -23U_0+52U_1-23U_2=0,$$
$$-23U_1+38U_2=0.$$
## Eliminar incógnitas sin invertir la matriz
Llama S a la suma de los valores extremos y D a su diferencia. Restar la última ecuación de la primera elimina el nodo central. La segunda da el valor central en función de S. Sumar las dos filas exteriores completa el cálculo.
$$38D=24,\qquad U_1=23S/52,\qquad (38-46\cdot23/52)S=24.$$
Así, D vale 12/19 y S vale 208/153. Las semisumas y semidiferencias devuelven los valores en las caras.
$$U_0\simeq0.99553,\qquad U_1\simeq0.60131,\qquad T_h=U_2\simeq0.36395.$$
La solución continua es exp(−t). En la salida vale 0,36788. El error relativo de dos elementos ronda el 1,07 %. La pequeña reflexión espuria surge de la discretización interior, aunque la frontera exterior sea exacta.
> Es un ejercicio de ensamblaje en vacío. El error de la lente resonante requiere su propio estudio.

# III | Resolver un sistema por cada q
## Qué necesita almacenar el computador
Llama G a la diagonal elemental y B a la entrada vecina. Las contribuciones de borde afectan los dos extremos. El sistema se obtiene probando sucesivamente con cada función «sombrero», que une los segmentos adyacentes al nodo. Con una lente homogénea, las únicas entradas distintas de cero son
$$G=a/h+ch/3,\quad B=-a/h+ch/6,\quad A_{j,j+1}=A_{j+1,j}=B,$$
$$A_{00}=A_{NN}=G-iP,\quad A_{jj}=2G\ (0<j<N),\quad b_j=-2iP\delta_{j0}.$$
Aquí δ vale uno si ambos índices coinciden y cero en otro caso. Los índices globales van de 0 a N. La matriz es simétrica bajo transposición. Conjugación y transposición juntas cambian en general sus coeficientes.
En formato CSC, cada columna guarda sus entradas y los índices de las filas ocupadas. En formato de banda se guardan directamente las tres diagonales. Ambos evitan almacenar un cuadrado lleno de ceros. La eliminación tridiagonal requiere trabajo proporcional a N.
## Recuperar una magnitud medible
Tras resolver, toma la última componente para la transmisión y resta la incidencia unitaria a la primera para obtener la reflexión. Llama z de salida a la posición de la segunda cara.
$$T_h=U_N,\qquad r_h=U_0-1,\qquad z_{\mathrm{sal}}=\Delta+d.$$
$$\widetilde H_z(q,z)=\frac{q}{\omega\mu_0} U_{\mathrm{inc}} T_h\, e^{ip_0(z-z_{\mathrm{sal}})}.$$
El símbolo U con subíndice «inc» recupera la amplitud física antes de normalizar. Esta expresión vale en el vacío posterior a la lente.
> Al mover el detector solo cambian la propagación exterior y la integral de recepción. Las soluciones de la lente se reutilizan.

# IV | Diferencias finitas conservativas
## El origen del segundo orden
En un tramo suave, Taylor expresa cada valor vecino mediante derivadas en el nodo central. Al sumar los desarrollos hacia ambos lados se cancelan las potencias impares. Las primas representan aquí derivadas en la coordenada adimensional.
$$u_{j\pm1}=u_j\pm hu'_j+\frac{h^2}{2}u''_j\pm\frac{h^3}{6}u'''_j+\frac{h^4}{24}u_j^{(4)}+O(h^5).$$
$$\frac{u_{j+1}-2u_j+u_{j-1}}{h^2}=u''_j+\frac{h^2}{12}u_j^{(4)}+O(h^4).$$
Esta aproximación requiere suavidad a ambos lados. En una interfaz cambia la pendiente. El objeto que debe empalmarse es el flujo F igual a a por la pendiente. Al expandir alrededor del punto medio de un intervalo homogéneo, la diferencia de sus extremos dividida por h estima la pendiente allí con error de orden dos.
## Balance en una celda
Integra la ecuación entre los puntos medios vecinos al nodo j. El flujo sale por un lado y entra por el otro. Aproxima el término local con el valor central.
$$F_{j+1/2}=a_{j+1/2}\frac{U_{j+1}-U_j}{h},\qquad F_{j-1/2}-F_{j+1/2}+chU_j=0.$$
Cada cara extrema conserva media celda y el flujo exterior conocido. Por ejemplo, a la izquierda se obtiene
$$\left(\frac{a}{h}+\frac{ch}{2}-iP\right)U_0-\frac{a}{h}U_1=-2iP.$$
El nodo interior acumula dos mitades. Se recupera también esta matriz al sumar por filas la masa de Galerkin y colocar esas sumas en la diagonal. La equivalencia permite compartir almacenamiento y resolución.
> Cada segmento utiliza su propio material. Promediar permeabilidades casi opuestas antes de invertirlas introduciría un divisor artificialmente pequeño. Las caras coinciden con nodos.

# IV | Integrar cerca de la incidencia rasante
## Una singularidad de coordenadas
La fuente aporta un factor inverso de p₀ y la medida radial contiene q. Supón que el resto del integrando es F, incluidos los factores de Bessel, la propagación y la transmisión. Cerca de la incidencia rasante conviene transformar la medida completa antes de sumar.
$$\mathcal{I}=\int_0^\infty F(q)\frac{q\,dq}{p_0},\qquad p_0=\sqrt{k_0^2-q^2}.$$
En la zona propagante, q igual a k₀ sen θ implica que su diferencial es k₀ cos θ por dθ. El mismo coseno está en p₀ y desaparece. En la zona evanescente, define s mediante el decaimiento en un espesor d. Derivar su cuadrado da q dq igual a s ds dividido por d².
$$q=k_0\sin\theta,\quad \frac{q\,dq}{p_0}=k_0\sin\theta\,d\theta,\quad 0<\theta<\frac{\pi}{2}.$$
$$s=d\sqrt{q^2-k_0^2},\quad p_0=is/d,\quad \frac{q\,dq}{p_0}=-\frac{i}{d}\,ds.$$
## Sumar con pesos
La regla de Gauss y Legendre usa n raíces del polinomio de Legendre de grado n en el intervalo abierto (−1,1). Sus pesos integran exactamente polinomios hasta grado 2n−1. Para un panel de centro b y semiancho l se transforma cada raíz y se multiplica su peso por l.
$$\int_{b-l}^{b+l} f(x)\,dx\simeq l\sum_{j=1}^n w_j f(b+l\xi_j).$$
Los nodos interiores evitan el extremo rasante. La regla de control divide el panel en n tramos iguales y suma cada valor central por la longitud del tramo. Ambas reglas conservan la fase.
> El cambio de variable elimina la dificultad del factor geométrico. Las variaciones rápidas de la propia lente aún requieren resolución espectral.

# IV | Resonancias y alcance del espectro
## Dónde hace falta más resolución
En una componente evanescente, una cara puede sostener un campo que decae a ambos lados. A q grande las pendientes normales del campo cambian de signo al cruzar la interfaz. El cambio de signo de la permeabilidad permite que la pendiente dividida por ella sea continua. Si las dos superficies interactúan aparecen modos acoplados sensibles a las pérdidas.
Para prever la región delicada, considera solo como diagnóstico el denominador de la transmisión continua. Con q mucho mayor que k₀, aproxima p y p₀ por iq. Extraer el factor común −q² deja
$$\frac{(p+mp_0)^2-(p-mp_0)^2 e^{2ipd}}{-q^2}\simeq (1+m)^2-(1-m)^2 e^{-2qd}.$$
Si m vale −1+iδ, el primer término es del orden de δ² en módulo y el segundo del orden de cuatro veces la exponencial. Igualar órdenes de magnitud estima el cambio de régimen.
$$4e^{-2qd}\sim\delta^2\quad\Longrightarrow\quad qd\sim\ln(2/\delta)\simeq7.60\quad(\delta=0.001).$$
## Qué aporta la cola
Esta estimación orienta el refinamiento. No predice un polo real ni establece el corte de integración. A q aún mayor, las pérdidas finitas limitan la respuesta y el vacío posterior amortigua con mayor rapidez las componentes más finas. Para un avance exterior L se tiene
$$\left|e^{ip_0 L}\right|=e^{-sL/d}.$$
Conviene examinar la cola cerca de la salida, donde L es pequeño, y los perfiles laterales extensos, donde las funciones de Bessel oscilan más deprisa en q.
> Una celda microscópica real limitaría la validez del medio homogéneo. Sin dimensiones de esa celda, la convergencia del corte solo valida la integral del modelo efectivo.

# IV | Qué comprueba una FFT bidimensional
## Pasar de una integral a muestras
Para entender la alternativa cartesiana, supón un campo muestreado en una caja de lados Lₓ y Lᵧ. En cada dirección caben N muestras separadas por Δ igual a L/N. Las ondas periódicas compatibles tienen números de onda separados por 2π/L. La transformada discreta directa en una dimensión aproxima la integral mediante una suma de rectángulos.
$$k_n=2\pi n/L,\qquad \widetilde f_n\simeq\Delta\sum_{j=0}^{N-1}f_j e^{-2\pi i jn/N}.$$
Los índices por encima de media malla representan frecuencias negativas en el orden habitual de la FFT. En dos dimensiones se combinan dos sumas, una por eje. La inversa incluye la celda espectral dividida por (2π)².
$$f_{jl}\simeq\frac{1}{L_x L_y}\sum_{n,m}\widetilde f_{nm}\,e^{2\pi i(jn/N_x+lm/N_y)}.$$
Como la inversa de NumPy ya divide por ambos números de muestras, se debe dividir además su salida por Δx Δy para recuperar el campo físico. Centrar la malla exige ordenar coherentemente las muestras de ambos espacios.
## Qué limita la comparación
La caja periódica repite la imagen. Aumentar L con Δ constante separa las réplicas y afina la malla espectral. Disminuir Δ con L constante eleva el límite de Nyquist.
$$\Delta k=2\pi/L,\qquad |k|_{\mathrm{Nyquist}}=\pi/\Delta.$$
Una FFT pierde precisión si la circunferencia rasante cae sobre nodos singulares o si la malla salta una banda resonante. Haría falta integrar cuidadosamente las celdas que cruzan esas regiones.
> La parte VII contrasta ambas inversiones. La reconstrucción radial integra el ángulo por simetría y conserva la dependencia en ambas coordenadas a través de la distancia transversal.

# IV | Optimizar la red y verificar el máximo
## Encontrar antes de comparar
Llama x a la reactancia propia normalizada en módulo e y a la mutua. Aquí son variables de red. Para cada x, el programa resuelve el sistema de dos puertos en una malla inicial de y entre cero y cuatro, con paso aproximado 0,05. Si el mejor punto está en el borde, duplica el alcance y repite.
Los dos vecinos del mejor punto delimitan la búsqueda escalar. Minimizar el negativo del módulo al cuadrado da la misma posición que maximizar el módulo. El método acotado de SciPy combina interpolación parabólica con pasos de sección áurea cuando una parábola resulta poco fiable.
## Otra prueba de la cresta de la parte II
En la red ideal, al tomar módulos al cuadrado y sustituir w igual a y², el denominador D resulta una cuadrática positiva para w no negativo.
$$F(w)=|S_{21}|^2=\frac{4w}{D(w)},\qquad D(w)=(w+1-x^2)^2+4x^2.$$
Al derivar el cociente, aparece D menos w veces su derivada. Los términos lineales en w se cancelan.
$$F'(w)=\frac{4[D-wD']}{D^2}=\frac{4[(1+x^2)^2-w^2]}{D^2}.$$
La pendiente cambia de positiva a negativa en el único cero interior. Allí D vale 4w y la transmisión alcanza la unidad.
$$y_{\mathrm{opt}}=\sqrt{1+x^2},\qquad \frac{|M|}{L}=\sqrt{1+x^{-2}}\simeq1+\frac{1}{2x^2}\quad(x\gg1).$$
Para x igual a tres, el máximo queda en la raíz de diez, fuera del cuadrado de la figura 4. Para x igual a cero, queda en y igual a uno.
> La curva describe una red reactiva a frecuencia fija. Una geometría concreta puede no realizar todas esas reactancias.

# IV | Convergencia y precisión numérica
## Separar las fuentes de error
Al duplicar N, el paso h se reduce a la mitad. Si el error dominante de una magnitud Q es proporcional a una potencia de h, la razón de errores permite estimar el exponente. Con referencia independiente usa errores absolutos. Sin ella, resta soluciones sucesivas tomadas en los mismos puntos.
$$p_{\mathrm{obs}}=\log_2\frac{|Q_h-Q_{h/2}|}{|Q_{h/2}-Q_{h/4}|}.$$
Cuatro resoluciones producen dos estimaciones sucesivas. Para soluciones suaves y estables se espera típicamente segundo orden en valores nodales de estos esquemas y primer orden en pendientes de elementos lineales. Las constantes pueden crecer cerca de una resonancia. Cuando las diferencias alcanzan el ruido de redondeo, el cociente deja de ser informativo.
## Residuo pequeño y solución sensible
El residuo mide cuánto incumple la solución calculada las ecuaciones discretas. Una medida escalada evita que una fuente intensa domine la comparación. El número de condición estima la amplificación posible de perturbaciones relativas.
$$\eta=\frac{\|b-AU\|}{\|A\|\,\|U\|+\|b\|},\qquad \kappa(A)=\|A\|\,\|A^{-1}\|.$$
Para separar errores, conserva fijo el resto de variables al variar la malla, el número de nodos de cuadratura y el corte. Compara amplitudes complejas antes de los logaritmos. Cerca de ceros, usa diferencias absolutas o normaliza con una escala global.
Un máximo plano puede variar poco en altura y mucho en posición. Refina el mapa y contrasta sus máximos con una búsqueda axial independiente. Si el máximo está en un extremo, identifica la restricción del intervalo.
> Un sistema bien resuelto todavía puede representar de forma insuficiente la física de los puertos o la estructura microscópica de la lente.
