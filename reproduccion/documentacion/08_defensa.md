# VIII | Preparar la sustentación en 38 minutos
## Un ensayo con lápiz y cronómetro
Minutos 0 a 5. Dibuja los planos de 0, 2, 6 y 8 mm. Marca el sentido de la corriente. Explica a un compañero qué mide una sonda puntual y qué integra una espira de 5 mm de radio.
Minutos 5 a 13. Repasa la parte II y reconstruye la cadena que une la corriente azimutal, el modo TE y el campo longitudinal. Explica qué representa cada uno de los dos factores de disco en la integral de flujo.
Minutos 13 a 21. Rehaz el ejemplo de dos elementos de la parte III. Rodea los términos que provienen de la radiación y señala en qué fila entra la excitación. Justifica el signo de la normal izquierda.
Minutos 21 a 28. Abre las figuras 4 a 7. Localiza la cresta de transmisión y después sigue, sobre el eje, cómo cambia el acoplamiento al alejar la receptora. Anota qué sucede con la carga mayor.
Minutos 28 a 33. Ensaya el guion de tres minutos. Usa los dos minutos restantes para explicar el control de pasividad y señalar qué aproximación cambia la altura del pico.
Minutos 33 a 38. Pide que te hagan tres preguntas al azar de las páginas siguientes. Contesta sin mirar y corrige con las respuestas.
## Distribución de los diez minutos
Dedica un minuto al problema, otro a la geometría, tres al método, dos a los resultados, dos a la validación y uno a las conclusiones. Reserva cinco minutos adicionales para preguntas. Ten disponibles el ejemplo de ensamblaje y las curvas de convergencia.

# VIII | Glosario para leer las figuras
## Del espacio al sistema lineal
Fasor. Número complejo que conserva amplitud y fase a una frecuencia. Con la convención eficaz, su módulo al cuadrado mide el promedio temporal del cuadrado de la señal real.
Armónico espacial. Onda plana transversal. Su número de onda q mide la rapidez de variación lateral en radianes por metro. La posición de la antena determina la fase con que se suma.
Evanescencia. Decaimiento exponencial en la dirección normal. Permite que sobrevivan detalles finos a corta distancia. Una sola componente decreciente en vacío tiene flujo medio normal nulo.
Modo superficial. Solución concentrada cerca de una interfaz. La interacción entre las dos caras de la lente puede aumentar considerablemente ciertas amplitudes espectrales.
Traza. Valor que toma un campo en la frontera. El operador de radiación relaciona la traza eléctrica con su derivada normal en el vacío.
Galerkin. Método que busca una aproximación en un espacio finito y exige que el residuo dé cero al probarlo con cada función de ese mismo espacio.
## Del flujo a la señal medida
Inductancia mutua. Flujo en la receptora por amperio de la emisora, calculado con corriente receptora impuesta nula. A frecuencia fija puede tener fase.
Adaptación. Condición de reflexión nula vista desde el puerto excitado. Si la red es ideal y sin pérdidas, toda la potencia incidente sale por el puerto opuesto.
Reciprocidad. Al intercambiar excitación y medición, la transferencia se conserva con referencias de puerto iguales.
Pasividad. Ninguna excitación simultánea de los puertos permite extraer más potencia media de la que entra en régimen estacionario.

# VIII | Guion oral · primeros 90 segundos
## Mientras muestras la geometría y la malla
Queríamos explicar por qué la señal transmitida alcanza un máximo cerca del plano imagen si el campo magnético de la emisora disminuye al alejarnos de la lente. Para contestar, calculamos primero el campo producido por un amperio y después resolvimos las corrientes de las dos antenas conectadas.
La placa es uniforme en las dos direcciones paralelas a sus caras. Eso permite descomponer la corriente circular en ondas planas independientes. Cada onda conserva su variación lateral y solo tenemos que resolver cómo cambia a través del espesor de la lente. La corriente de la espira excita la polarización eléctrica transversal.
Aquí se ve la malla. Para cada onda multiplicamos la ecuación de Maxwell reducida por una función de prueba e integramos por partes. Así podemos representar el campo con segmentos rectos. Cada segmento conecta dos nodos y aporta una matriz de dos por dos.
Al sumar esas matrices obtenemos un sistema de tres diagonales. En las caras imponemos las condiciones de salida del vacío e incorporamos la onda procedente de la espira. El último valor que entrega el sistema nos dice cuánto campo eléctrico atraviesa la placa.
> Pausa de ensayo. Señala el último nodo antes de pasar al mapa. Si necesitas acortar esta parte, conserva la explicación de la integración por partes y la frase que identifica qué magnitud se resuelve.

# VIII | Guion oral · últimos 90 segundos
## Mientras señalas los cortes sobre el eje
Con la ley de Faraday convertimos la respuesta eléctrica de cada onda en campo magnético. Sumamos sus contribuciones con una cuadratura radial. Para calcular la inductancia mutua integramos el flujo en todo el disco receptor. Las funciones de Bessel incorporan la forma circular de ambas antenas.
Después resolvimos la red de dos puertos. En el modelo reactivo ideal, al alejar el detector de la placa, la inductancia mutua disminuye y pasa por el valor que adapta la entrada. En ese instante la reflexión desaparece. El máximo axial ocurre a unos siete coma ocho milímetros de la fuente. El campo sin detector, en cambio, sigue disminuyendo.
Al aumentar la resistencia en serie circula menos corriente por la receptora y cambia la posición del máximo. La carga más alta produce su mayor señal en el primer punto del intervalo.
Comprobamos la respuesta de la lente con una solución independiente y refinamos la malla y la integral. También revisamos la pasividad. Cuando incluimos la radiación y la reflexión de la placa en las impedancias propias, la transmisión máxima disminuye casi cinco decibelios. Por eso la posición del pico y su altura merecen conclusiones distintas.
> Pausa de ensayo. Deja visibles los tres modelos de impedancias. Si te preguntan por la ganancia aparente, explica qué parte de la matriz disipa potencia antes de citar un número.

# VIII | Preguntas 1 a 4 · reducción física
## 1. ¿Qué se conserva al reducir a una dimensión?
Las dos componentes laterales del vector de onda se conservan al cruzar cada interfaz plana porque las propiedades materiales solo cambian en z. La rotación alrededor del eje permite integrar el ángulo. Al sumar las ondas recuperamos la dependencia transversal, incluida la respuesta para una espira lateralmente desplazada.
## 2. ¿Por qué solo aparece TE?
La corriente circula por un contorno cerrado en el plano. Carece de componente normal y su divergencia transversal es cero. En Fourier eso implica que es perpendicular al vector de onda lateral. En estas capas isótropas esa orientación excita TE. Una alimentación localizada que rompiera la simetría exigiría revisar esta hipótesis.
## 3. ¿Por qué hay un disco si el hilo es circular?
Una hoja uniforme de dipolos magnéticos normales genera una corriente equivalente en su borde. Las corrientes de pequeños lazos vecinos se cancelan en el interior y se suman en la periferia. La orientación del momento fija el sentido de circulación. El área del disco determina además el límite de su transformada cuando q tiende a cero.
## 4. ¿Qué se pierde al idealizar el material?
Se reemplaza la estructura interna por dos parámetros a 3 GHz. La simulación puede incluir variaciones laterales tan rápidas que una celda real deje de ser pequeña frente a su periodo. Para estimar ese error necesitaríamos conocer la geometría de las celdas y su respuesta a números de onda elevados.

# VIII | Preguntas 5 a 8 · Galerkin
## 5. ¿Dónde está el paso variacional?
Exigimos que el residuo integrado contra cada función de prueba conjugada se anule, incluidos los términos de frontera. Tras integrar por partes solo quedan primeras derivadas. Elegir para las pruebas las mismas funciones lineales que para la aproximación produce Galerkin. Cada prueba genera una fila del sistema complejo.
## 6. ¿Qué energía minimiza el algoritmo?
La condición que utilizamos es de estacionariedad respecto al campo de prueba. Los coeficientes pueden cambiar de signo y tener parte imaginaria. Además, las fronteras dejan salir energía. La forma evaluada sobre un campo puede ser compleja, de modo que interpretarla como un costo real positivo llevaría a una conclusión injustificada.
## 7. ¿Por qué cada fila tiene pocos términos?
Una función nodal interior crece desde el vecino izquierdo y decrece hasta el vecino derecho. Solo se solapa en intervalos de longitud positiva con esas dos funciones vecinas y consigo misma. La suma de las matrices locales llena tres diagonales. En los extremos hay un solo elemento y una condición exterior.
## 8. ¿Por qué comparar con diferencias finitas?
El balance conservativo aproxima flujos en las caras de una celda y evalúa el término local en el nodo. Galerkin integra productos de funciones de base. En esta malla uniforme, concentrar la masa de Galerkin recupera la otra discretización. Comparten condiciones de frontera, por lo que conviene contrastar ambas con la solución continua.

# VIII | Preguntas 9 a 12 · ondas y fronteras
## 9. ¿Cómo llega la fuente a la primera fila?
El salto que produce la corriente en el origen fija la amplitud que viaja por los 2 mm de vacío. En la cara izquierda escribimos el campo total como suma de incidente y reflejado. Al eliminar la amplitud reflejada de la derivada normal aparece el término conocido de excitación. La cara derecha solo admite salida.
## 10. ¿Qué signo tiene la raíz longitudinal?
Con dependencia espacial exp(i p z), una parte imaginaria positiva amortigua la onda hacia la derecha. En vacío propagante tomamos la raíz real positiva. En la placa doble negativa las pérdidas seleccionan una raíz con parte real negativa. El FEM resuelve la ecuación interior sin necesitar esa raíz explícita.
## 11. ¿De dónde sale la amplitud tan grande?
Los modos superficiales de las dos caras se acoplan. En el muestreo principal el módulo de la transferencia entre caras se acerca a mil para q alrededor de 1900 rad/m. Esta cifra se refiere a una amplitud evanescente antes de incluir los recorridos en vacío. Carece de interpretación directa como ganancia de potencia.
## 12. ¿Mejoraría el foco sin pérdidas?
Al disminuir la pérdida material aumenta el intervalo de armónicos evanescentes que puede recuperar el modelo ideal. También aumentan la sensibilidad de la solución y la exigencia de resolución. Antes de interpretar ese límite habría que repetir la convergencia y comprobar a qué escalas sigue siendo defendible la aproximación homogénea.

# VIII | Preguntas 13 a 16 · medición
## 13. ¿Bastaría medir el campo en el centro?
A 8 mm sobre el eje, la parte real del campo central multiplicada por el área y la permeabilidad del vacío da un flujo de 22,15 nWb con 1 A. Al integrar sobre el disco obtenemos 18,66 nWb, equivalentes a una inductancia mutua real de 18,66 nH. La variación espacial dentro del detector afecta incluso la posición de adaptación.
## 14. ¿Por qué el máximo ocurre antes de 8 mm?
El modelo estático da una inductancia propia de 20,72 nH. Para adaptación exacta, con puertos de 50 Ω, la red ideal requiere una mutua real de 20,89 nH. Al alejar la espira, su acoplamiento pasa por ese valor a 7,83 mm. Para cuando llega a 8 mm ya es menor.
## 15. ¿El pico significa que el campo se concentra?
En el eje, la amplitud del campo sin detector cae desde unos 2983 A/m en el extremo cercano hasta 224 A/m en el plano imagen. La transmisión depende de cómo el acoplamiento cambia las dos corrientes. Con acoplamiento excesivo también se refleja potencia, aunque el campo de partida sea grande.
## 16. ¿Qué cambia al añadir 5000 Ω?
La corriente inducida disminuye. A 8 mm, para un vatio incidente en el modelo reactivo, pasa de 106 mA a 2,48 mA aproximadamente. El detector perturba menos a la emisora. La forma de la curva se acerca a la del flujo de la fuente, promediado espacialmente por el disco receptor.

# VIII | Preguntas 17 a 20 · pasividad
## 17. ¿Por qué aparecen tres modelos de red?
La red reactiva conserva la parte real de la inductancia mutua para estudiar la adaptación ideal. La mixta conserva toda la mutua compleja y deja las inductancias propias reales. La dinámica incluye también radiación y reacción de la placa en la diagonal. Separarlas permite identificar qué supuesto cambia la potencia entregada.
## 18. ¿Qué revela el pico de +0,33 dB?
Con diagonal puramente reactiva y resistencia mutua distinta de cero, la parte hermítica de la matriz de impedancias tiene dos autovalores opuestos. Una combinación de corrientes produciría potencia neta. El resultado del modelo mixto revela una omisión de disipación propia. Recortar la curva ocultaría ese diagnóstico.
## 19. ¿Basta mirar la transmisión?
También importan la reflexión y las excitaciones simultáneas. Para una matriz de impedancias se exige que su parte hermítica sea semidefinida positiva, pues determina la potencia media absorbida para cualquier par de corrientes. En la red ideal sin carga adicional, reflexión y transmisión deben sumar uno al sumar sus módulos al cuadrado.
## 20. ¿Cuál es la predicción más realista?
El cálculo dinámico incorpora más mecanismos de pérdida y da un máximo axial de −4,84 dB sin resistencia adicional. Sigue suponiendo corriente uniforme y una placa infinita. Para predecir una medición concreta habría que caracterizar también el conductor, la alimentación, la geometría finita y los parámetros efectivos del dispositivo real.

# VIII | Preguntas 21 a 24 · verificación
## 21. ¿Cómo se distingue cada fuente de error?
Se cambia una resolución por vez. El número de elementos afecta la solución en la placa. El orden de cuadratura y el corte afectan la integral por motivos distintos. El paso del mapa afecta el muestreo visual. Para el máximo axial se refina la posición y se comprueban además ambos extremos.
## 22. ¿Un residuo pequeño garantiza precisión?
Garantiza que la solución satisface aproximadamente las ecuaciones discretas en la escala usada. Si la matriz está mal condicionada, una perturbación pequeña puede cambiar mucho el campo. Cerca de la resonancia conviene examinar juntos el residuo, el error frente al control independiente y la evolución al refinar.
## 23. ¿Cómo se contrastó la ecuación impresa?
Partimos de las condiciones de continuidad y exigimos recuperar la propagación saliente al sustituir la placa por vacío. La expresión impresa exige revisar la orientación longitudinal y las unidades de la fuente antes de compararla con el campo por amperio. No usamos una constante ajustada a la altura de la curva publicada.
## 24. ¿Esto valida el experimento de Mesa?
Las comparaciones numéricas prueban la implementación dentro de las hipótesis elegidas. La semejanza con las figuras teóricas del artículo se juzga visualmente. La figura experimental utiliza otra lente, de tipo magnetoinductivo. El resultado defendible es que un detector conocido puede localizar un máximo de transmisión cerca del plano imagen. Reconstruir una fuente desconocida sería otro problema.
