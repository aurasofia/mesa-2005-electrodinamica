# V | Del dibujo a las variables
!fig1
La primera espira está en z = 0. El dibujo sitúa el detector en la imagen geométrica para indicar distancias. Durante el barrido su centro pasa por otras alturas y posiciones laterales. Las elipses representan espiras circulares vistas en perspectiva. Su radio es de 5 mm y el del hilo, 0,2 mm. La losa se prolonga indefinidamente en x e y.
## Dónde se fijan los datos
parametros.py trabaja en metros. Escribe 4e−3 para 4 mm. F, W y K representan frecuencia, frecuencia angular y número de onda de vacío. Las constantes de scipy.constants dan λ₀ = 99,931 mm y k₀ = 62,875 m⁻¹. La diferencia con 100 mm es redondeo. El archivo documentacion/parametros.csv distingue las cifras publicadas, las derivadas y las elecciones de este proyecto.
En la fuente se impone 1 A para extraer inductancias. En la red se impone una onda de 1 √W en el primer puerto y cero en el segundo. El generador mantiene esa condición mientras cambian las dos corrientes.
> El artículo de referencia es F. Mesa, M. J. Freire, R. Marqués y J. D. Baena, Physical Review B 72, 235117 (2005), DOI 10.1103/PhysRevB.72.235117. La figura 9 mide otra realización, una lente magnetoinductiva. Aquí se modela la losa efectiva de las figuras 1 a 7.

# V | Cómo seguir una ejecución
## Ruta electromagnética
@ Corriente circular | D₁ y salto | Incidencia en la cara
@ Modos TE | Galerkin P1 | T y reflexión
@ Hankel y D₂ | Flujo complejo | M en henrios
@ Red de dos puertos | Corrientes y ondas | Mapas y perfiles
ejecutar_todo.py llama primero a figuras45.ejecutar. Esa rama es independiente de la lente. sistema_dos_puertos.py resuelve muchas matrices 2 × 2 con numpy.linalg.solve. La última dimensión enumera los dos puertos. optimizacion.py muestrea y, acota el máximo y llama a scipy.optimize.minimize_scalar. figuras45.py calcula los errores al final.
## Pseudocódigo de la rama de Maxwell
~ seleccionar q y pesos con dos cambios de variable
~ para cada q
~     integrar el elemento en coordenada t
~     ensamblar tres bandas y excitar la frontera izquierda
~     resolver, guardar u[N] y u[0] − 1
~ para cada z, propagar en vacío las trazas de salida
~ integrar con J0 para H y con J0 D2 para el flujo
~ para cada carga, resolver dos puertos y localizar extremos
~ comparar por separado con la referencia y exportar
La solución cara a cara se reutiliza. Un barrido de 1033 × 481 posiciones con 696 nodos espectrales necesita 696 sistemas de Maxwell para su espectro principal. El espectro ampliado, las mallas de control y las pruebas añaden sus propias resoluciones.

# V | Del elemento a la solución de SciPy
## fem_espectral.py
elemento devuelve la diagonal local y la entrada cruzada. ensamblar usa que todos los segmentos tienen igual tamaño y material. En la banda central coloca dos contribuciones por nodo interior y una por extremo. En ambos extremos suma −g, con g = i p₀ d. Cada extremo pertenece exactamente a una interfaz. El segundo miembro introduce −2g en la cara iluminada.
~ diag = a/h + c*h/3
~ enlace = -a/h + c*h/6
~ ab[0, 1:] = ab[2, :-1] = enlace
~ ab[1, :] = 2*diag
~ ab[1, [0, -1]] = diag - g
~ b[lado*n] = -2*g
~ u = solve_banded((1, 1), ab, b, check_finite=False)
El formato ab almacena Aᵢⱼ en la posición (1 + i − j, j). El primer y el último hueco de las bandas externas se dejan a cero. La rutina resuelve con eliminación y pivoteo. Se comprueba después que u sea finita. La opción disperso=True construye CSC con scipy.sparse.diags y resuelve mediante spsolve. La prueba de ambos caminos detecta errores de índices.
## Una comprobación interactiva
~ from fem_espectral import resolver_modo
~ u, ab, b = resolver_modo(1900., 4096)
~ print(abs(u[-1]), ab.shape)
Se obtiene una magnitud cercana a 999 y tres filas de 4097 números. fdfd_espectral.py conserva estas fronteras, pero celda calcula el flujo por diferencia y añade la reacción en el nodo. Puede compararse su último valor con el de Galerkin.

# V | Del arreglo de modos a cada píxel
## espectro_angular.py
nodos combina paneles de θ y s. scipy.special.roots_legendre proporciona nodos y pesos en el intervalo de −1 a 1. regla cambia el centro y el tamaño de cada panel. scipy.special.j1 produce el disco. La división con where evita evaluar cero entre cero. El objeto Modos almacena cinco vectores de longitud Nq.
~ fase = np.exp(1j*np.outer(z-D, self.p))
~ a = self.pesos(r, r2)*self.T
~ campo_o_flujo = (fase*a) @ j0(np.outer(self.q, x))
El producto exterior forma todas las parejas de z y p₀. La fase mide Nz × Nq. La multiplicación por a reutiliza el vector espectral en cada fila. El segundo producto exterior forma todos los qx. La matriz de Bessel mide Nq × Nx. El operador @ suma el eje común q y deja Nz filas por Nx columnas. No es necesario almacenar un tensor con tres índices.
## Un valor comprobable en la consola
~ from espectro_angular import calcular
~ modos = calcular()
~ print(modos.evaluar(.008, r2=.005).item()*1e9)
La parte real de M es aproximadamente 18,66 nH. Si omites r2, recibes Hz en A/m para 1 A. La magnitud en ese punto es 224,4 A/m.
> inductancias.py separa el cálculo de la espira delgada, la regularización estática y el retardo. Modos.propia añade el término reflejado. green_referencia.py contiene la expresión publicada y la referencia deducida. Los mapas utilizan las trazas de fem_espectral.py.

# V | De la matriz Z a los archivos
## simulaciones.py
red recibe autoinductancias y mutua en H, multiplica por −iω y añade R solo a la diagonal receptora. Devuelve cuatro cantidades. La primera da la transmisión, la segunda es I₂, la tercera la reflexión y la cuarta permite auditar pasividad. eje selecciona el modelo. pico compara los extremos con todos los máximos locales encontrados en 241 puntos y refina cada intervalo candidato. Ningún paso impone que el óptimo ocurra en 2d.
barridos calcula las curvas y guarda figuras 2, 3, 6 y 7 en formato numérico. En los mapas CSV, x cambia más rápido que z/d. El paso en x es variable. Conviene leer las coordenadas guardadas en vez de reconstruirlas con un intervalo uniforme.
## Cómo repetir las pruebas
~ python3 ejecutar_todo.py --rapido
~ python3 ejecutar_todo.py
~ python3 -m unittest discover -s tests -v
En una instalación nueva crea primero el ambiente indicado en README.md. El modo rápido escribe en rapido/. Usa 1024 elementos para el mapa principal y seis nodos de Gauss por panel. El informe describe la corrida completa. El parámetro --destino permite separar otra ejecución.
validacion.py mide errores por modo, por integral y por muestreo. datos.py guarda las tablas. fft_control.py comprueba la inversión en el plano imagen. graficas.py recibe los arreglos calculados y los convierte en gráficos. Los contornos son una representación de los datos. Los CSV mantienen la escala original incluso fuera de la ventana de color.
> Para estudiar un error abre primero metricas.json. Identifica si pertenece a la red, al campo o a una prueba de referencia. Después consulta la tabla del mismo experimento. El anexo del informe conserva el código utilizado.
