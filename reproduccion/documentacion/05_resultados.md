# VI | Figura 4 · dos antenas acopladas
!fig4
## Qué se varió
Fijamos Z₀ = 50 Ω, R = 0 y dos reactancias propias iguales. En la figura x e y son razones de reactancias, distintas de las coordenadas de posición. Se resolvieron 151 × 151 sistemas complejos para x e y entre 0 y 3, con paso de 0,02. La amplitud de salida b₂ se calculó después de obtener corrientes y tensiones.
Al anular el acoplamiento, el segundo puerto queda aislado. Si y aumenta demasiado para un x dado, la impedancia que la receptora refleja en la emisora dificulta excitarla. La franja clara señala los valores intermedios que adaptan la entrada.
## Comparación
La superficie y la curvatura de la zona de mayor transmisión concuerdan visualmente con la figura 4 de la página 235117-3. El mapa y la curva superpuesta son ayudas de lectura. El error absoluto complejo máximo frente a (5) fue 7,85 × 10⁻¹⁶ y el desbalance máximo de potencia fue 1,11 × 10⁻¹⁵ para 1 W de entrada.
> El barrido explora reactancias de una red ideal a una frecuencia. Los pares con |M| mayor que L no describen una matriz magnetostática de energía positiva de dos espiras aisladas en vacío. La lente opera en un régimen resonante.

# VI | Figura 5 · buscar la adaptación
!fig5
## Procedimiento numérico
Para cada x, el programa prueba y desde 0 hasta 4 con paso inicial 0,05. Si el máximo cae en el borde superior, duplica el intervalo. Los dos vecinos del mejor punto delimitan la optimización de −|S₂₁|². La condición analítica se aplica al terminar.
| x | y óptimo numérico | Raíz teórica | Transmisión
| 0 | 1,000000 | 1,000000 | 1,000000
| 1 | 1,414214 | 1,414214 | 1,000000
| 2 | 2,236068 | 2,236068 | 1,000000
| 3 | 3,162278 | 3,162278 | 1,000000
El mayor error absoluto en y fue 2,46 × 10⁻⁸. Cerca de un máximo, el cambio en la altura es cuadrático en el desplazamiento. Dos valores cercanos de y pueden producir la misma altura en doble precisión. Fijar una tolerancia de posición extremadamente pequeña no evita ese límite.
> Mesa corta la ordenada en 3. La curva sale de esa ventana al superar x = √8. El resultado para x = 3 muestra por qué convenía ampliar la búsqueda. Cuando x crece, y − x = 1/(y + x) disminuye y la condición se acerca a |M| = L.

# VI | Figura 2 · campo sin detector
!fig2
## Leer el mapa
Calculamos la magnitud de Hz de una espira de 5 mm con corriente eficaz de 1 A. La escala es el logaritmo decimal del valor en A/m. La línea punteada marca z = 2d. A la altura inferior de la ventana, z = 6,4 mm, la distancia a la cara es solo 0,4 mm. Allí el eje registra el máximo de la ventana, 2983 A/m. En la imagen ideal disminuye a 224,4 A/m y al final del intervalo a 63,7 A/m.
La concentración lateral y las oscilaciones próximas a la superficie también se aprecian en la figura 2 de Mesa. Los contornos calculados aquí resuelven más estructura que la impresión original. Su aspecto depende de la resolución y del intervalo de color.
> El campo de la fuente con lente incluye la respuesta del material, pero no la corriente secundaria del receptor. Llamarlo campo sin detector distingue este experimento del que mide potencia en una segunda antena.

# VI | Figura 3 · planos conjugados
!fig3
## Qué campo se toma como objeto
El artículo compara los planos 0,3d, 1,7d y 2,3d. La curva de vacío directo en 0,3d representa el campo de la espira aislada. Los perfiles de 0,3d directo y 2,3d transmitido son próximos en forma, con una discrepancia máxima compleja normalizada de 0,110 sobre el corte. En 1,7d persisten armónicos grandes y aparecen oscilaciones laterales.
## Una diferencia que importa
La cuarta curva suma el campo que vuelve de la losa hacia el plano 0,3d. Con pérdidas finitas, la reflexión evanescente puede ser grande aunque la reflexión de una onda propagante normal sea diminuta. El campo total entre la fuente y la lente difiere del campo directo que sirve como objeto ideal.
> Esta comparación es auxiliar. No se usó la supuesta igualdad de perfiles para normalizar la fuente. La coincidencia de algunos contornos en escala logarítmica tampoco demuestra igualdad de fase.

# VI | Figura 6 · mapa de transmisión
!fig6
## Qué se resolvió en cada posición
Con R = 0, la red ideal utiliza las reactancias correspondientes a L = 20,724 nH y a la parte real del flujo mutuo complejo por amperio. Se conserva la señal compleja del puerto y se calcula 20 log₁₀ de su módulo. En el mapa hay 1033 abscisas y 481 alturas. Se usa el intervalo de color de −70 a 0 dB, sin modificar los datos almacenados.
El máximo sobre el eje aparece en z/d = 1,957382, es decir, z = 7,8295 mm. Queda unos 0,1705 mm antes del plano imagen. En 8 mm la señal axial ya vale −2,54 dB. El máximo axial concuerda cualitativamente con la región iluminada en el centro de la figura 6 publicada.
> En el mapa discreto, las muestras de x = ±0,19 mm y z/d = 1,955 alcanzan |S₂₁| ≈ 0,99999999994. En el modelo ideal hay varias posiciones que satisfacen la adaptación. El argumento de máximo de una matriz no determina por sí solo un foco único.

# VI | Qué cambia al acercar la receptora
!detalle6
## El origen de la cresta
Para las dos espiras, ωL/Z₀ = 7,813. La condición de adaptación en la red sin pérdidas exige una mutua real de magnitud cercana a 20,89 nH. Cerca de la lente, sobre el eje, Re M llega a 75,42 nH. En z = 2d ya ha descendido a 18,66 nH. Por continuidad cruza la condición intermedia. Un desplazamiento lateral puede reducir el acoplamiento y producir el mismo cruce a otra altura.
El panel izquierdo amplía los primeros tres milímetros a cada lado del eje. La doble rama se distingue mejor que en el gráfico de cien milímetros de ancho. A la derecha se cambia el modelo de las diagonales y la escala de color. La reacción propia varía con la posición, disipa potencia y elimina la degeneración visible en el modelo ideal.
## Qué se puede afirmar
La identificación del máximo axial es robusta frente a la discretización. Su altura y la forma de los contornos cercanos son sensibles a la aproximación de impedancias. La figura publicada no proporciona suficientes datos para establecer si resuelve esa estructura fina.
> La variante dinámica da su máximo axial en 7,871 mm, con −4,84 dB. Es una prueba de sensibilidad del modelo de antenas a la misma frecuencia. No es un ajuste a la figura experimental 9.

# VI | Comparar campo, flujo y transmisión
!perfiles6
La comparación usa magnitudes divididas por el máximo de cada curva. Así se comparan formas de cantidades con distintas unidades. El gráfico izquierdo recorre el eje. El derecho corta el plano z = 2d. Los datos de eje.csv y transversal.csv permiten recuperar escalas físicas y valores absolutos.
## Por qué el centro del disco engaña
En la imagen ideal, sobre el eje, la integral da M = (18,6618 + 0,1007i) nH. Multiplicar el campo central por el área daría una parte real de 22,147 nH. La sobreestimación es de aproximadamente 18,7 %. El campo cambia apreciablemente a lo largo de los 5 mm del radio receptor.
$$\frac{22.147-18.662}{18.662}\simeq 0.187$$
## Perturbación de la medida
El detector suma su propio campo al de la fuente. La relación entre las corrientes depende del mismo flujo que se desea medir. Así, la transmisión puede alcanzar un máximo mientras el campo impuesto por una fuente de corriente constante sigue cayendo. Con carga alta disminuye el campo secundario y la curva de transmisión se parece más a la de la mutua. Queda el promedio sobre una abertura finita.
> En una defensa conviene presentar este gráfico junto a la figura 6. Señala primero el decaimiento axial de Hz y después el máximo de la señal de puerto.

# VI | Figura 7 · cinco resistencias
!fig7
Las cargas de 0, 100, 500, 1000 y 5000 Ω son las de la leyenda de la página 235117-4. El barrido conserva Z₀ = 50 Ω en ambos puertos. Las marcas indican máximos refinados o el extremo de la ventana. Las corrientes son eficaces para 1 W incidente.
| R (Ω) | z/d | z (mm) | Pico (dB) | I₂ (mA) | Tipo
| 0 | 1,95738 | 7,8295 | 0,00 | 141,42 | Interior
| 100 | 1,94637 | 7,7855 | −5,95 | 71,25 | Interior
| 500 | 1,86541 | 7,4617 | −14,49 | 26,67 | Interior
| 1000 | 1,78897 | 7,1559 | −18,34 | 17,12 | Interior
| 5000 | 1,60000 | 6,4000 | −26,22 | 6,91 | Borde
La secuencia, los niveles y el desplazamiento hacia la cara de salida se parecen a los de Mesa. El primer máximo parece algo más a la derecha en nuestra curva. Es un cotejo visual. Para 5000 Ω la curva decrece dentro de la ventana. Se desconoce dónde quedaría el mayor valor al prolongarla hacia la cara.

# VI | La corriente como medida de perturbación
!corriente7
## De la ordenada en dB a amperios
Con el puerto 2 adaptado, a₂ = 0 y b₂ = −√Z₀ I₂. Si la onda incidente tiene módulo 1 √W, una lectura de 0 dB equivale a 1/√50 A, aproximadamente 141,42 mA. Para R = 500 Ω la amplitud en el máximo vale 10 elevado a −14,49/20. Resultan 26,67 mA.
A posición fija, en z = 8 mm, la corriente pasa de unos 106 mA sin resistencia adicional a 2,48 mA con 5000 Ω. Puesto que el modelo es lineal, reducir la corriente limita el campo secundario y la reacción sobre el generador.
> La amplitud registrada en el puerto excluye la potencia disipada en la resistencia serie. El balance debe sumar R|I₂|². El error máximo de ese balance en las cinco curvas reactivas fue 1,11 × 10⁻¹⁵ W.

# VI | La elección de impedancias importa
!cargas_modelos
## Conservar la fase y comprobar las diagonales
Las dos variantes usan M compleja. En la mixta queda la diagonal emisora estática sin resistencia. El máximo axial con R = 0 llega a +0,333 dB. La variante dinámica añade retardo propio en el vacío y el campo reflejado que vuelve a cada espira. La autoinductancia compleja de la fuente resulta aproximadamente (21,122 + 1,478i) nH.
| R (Ω) | z/d dinámico | Pico dinámico (dB) | Pico mixto (dB)
| 0 | 1,96764 | −4,84 | +0,33
| 100 | 1,96507 | −8,89 | −5,79
| 500 | 1,91724 | −16,56 | −14,44
| 1000 | 1,86887 | −20,78 | −18,31
| 5000 | 1,75445 | −31,04 | −26,21
La carga de 5000 Ω da un máximo interior en el caso dinámico. Al acercar la antena a la cara, crece tanto su reacción propia que R deja de dominar. La conclusión sobre el borde corresponde únicamente a los modelos de diagonal estática.
> Las tres redes se identifican en maximos.csv y fig7.csv. El artículo no especifica todos los detalles numéricos de su autoinductancia ni cómo trata la parte disipativa cruzada. La separación en variantes es una decisión de esta reconstrucción.
