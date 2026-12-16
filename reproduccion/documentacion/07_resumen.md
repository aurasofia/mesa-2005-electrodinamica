# VIII | Resumen de equipo · la pregunta
!perfiles6
## ¿Qué se enfoca?
Una lente plana con permitividad y permeabilidad negativas recupera parte del espectro evanescente de la fuente. Esos armónicos contienen detalles transversales pequeños. En el vacío posterior decaen con la distancia. La imagen lateral puede conservar estructura fina sin que el campo tenga un máximo axial en el plano imagen.
A 3 GHz estudiamos dos espiras de radio 5 mm a ambos lados de una lente de 4 mm. La primera está a 2 mm de la cara inicial. La imagen geométrica cae a 8 mm de la fuente. La figura compara tres observables normalizados, el campo de la emisora, su flujo por amperio y la señal que sale por el puerto receptor.
## Qué calculamos
Para cada número de onda transversal resolvimos la ecuación TE de Maxwell mediante elementos finitos lineales de Galerkin. La simetría de las espiras permitió integrar el ángulo analíticamente y la coordenada radial por cuadratura. El flujo complejo incorpora los dos discos completos. A partir de la matriz de impedancias resolvimos las corrientes de los dos puertos.
> La figura 4 es un barrido algebraico y la 5 una optimización. Las figuras 6 y 7 requieren el cálculo electromagnético de la mutua. La referencia analítica sirvió para medir errores. El artículo de Mesa et al., Physical Review B 72, 235117 (2005), es la referencia principal.

# VIII | Resumen de equipo · la respuesta
!fig7
## El resultado que conviene mostrar
En la red reactiva, el máximo axial con espiras iguales ocurre a 7,830 mm. La altura depende de la adaptación mutua. El máximo del campo sin detector en la ventana está a 6,4 mm. Al aumentar la resistencia serie, se debilita la corriente secundaria y la señal se aproxima al comportamiento del flujo recibido. Con 5000 Ω el mayor valor de esta ventana está en su extremo inferior.
## Qué comprobamos
Con 4096 elementos y 696 modos el error relativo global de la mutua frente a la solución espectral independiente fue 3,28 × 10⁻⁵ en los puntos de control. Se contrastaron seis mallas, dos cuadraturas y dos discretizaciones. La comparación con las curvas de Mesa fue visual.
La red reactiva emplea Re M. Si se inserta M compleja sin corregir las diagonales aparece +0,33 dB en el eje y se viola la pasividad. El control con radiación y reflexión propias da −4,84 dB y sitúa el pico en 7,871 mm.
> La conclusión depende de distinguir campo, flujo y potencia transmitida. La posición axial es mucho más estable que la altura frente al cambio de impedancias. No se ensayó una lente física ni se identificaron las pérdidas de un dispositivo experimental.

# VIII | Ecuaciones para la sustentación
| Paso | Expresión breve | Dónde revisarla
| Escala | k₀ = ω/c, q² = kₓ² + kᵧ² | parametros
| Fuente | Dᵣ = 2πr J₁(qr)/q | disco
| Salto | [u′/m] = −ωμ₀ q I D₁ | Parte II
| Faraday | H̃z = q u/(ωμ₀ m) | Parte II
| Elemento | A₁₁ = a/h + ch/3 | elemento
| Vecino | A₁₂ = −a/h + ch/6 | elemento
| Cara | g = i p₀d, b₀ = −2g | ensamblar
| Transmisión | T = u normalizada en t = 1 | espectro
| Inversión | q dq J₀(qρ)/(2π) | Modos.evaluar
| Flujo | M = μ₀ ∫ Hz dA₂ / I₁ | Modos.pesos
| Puertos | (Z + Z₀ Id) I = 2√Z₀ a | resolver
| Lectura | S₂₁ = b₂/a₁ para a₂ = 0 | red
| Óptimo ideal | y² = 1 + x² | buscar_maximo
| Pasividad | Re Z₁₁ Re Z₂₂ ≥ (Re Z₁₂)² | red
## Dos aclaraciones de notación
El salto y Faraday usan el campo espectral dimensional u. La variable del elemento es ese campo dividido por su incidencia en la primera cara, y las primas cambian a derivadas respecto de t. Por eso la fuente que llega al código está normalizada. El símbolo a designa el coeficiente 1/m en el elemento y el vector de ondas incidentes en la red.
La última desigualdad presupone reciprocidad y ambas resistencias diagonales no negativas. En el óptimo, x e y son reactancias normalizadas de las figuras 4 y 5. La localización espacial requiere calcular M de nuevo para cada posición.
> Pregunta de control. ¿En qué paso entra la forma del detector? En D₂, al integrar el flujo. La carga aparece después, al construir Z₂₂. Cambiar la resistencia y cambiar el radio son experimentos distintos.
