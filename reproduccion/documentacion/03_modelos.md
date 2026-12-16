# II | Cómo comprobar la ecuación (3)
En green_referencia.py se conservan dos funciones para que la comparación sea auditable. La función impresa_3 evalúa el texto publicado tras una factorización algebraica. La función green implementa la referencia derivada de Maxwell con la corriente de la espira. Llamemos Gᵢ a la expresión impresa en la página 235117-2. Sustituimos β₀ = p₀, β = p y μ = μ₀m, con las ramas ya definidas. Antes de simplificar, el cociente es
$$G_{\mathrm{i}}(z)=\frac{-2q^2p\exp[-ip_0(z+d)]}{\omega\mu_0^2[(p-mp_0)^2\exp(ipd)-(p+mp_0)^2\exp(-ipd)]}.$$
Multiplicamos arriba y abajo por −exp(ipd). El denominador, salvo el factor ωμ₀², coincide con el de T. Llamemos Q a ese denominador de T. Evaluar la expresión con argumento −z transforma −i p₀(z + d) en i p₀(z − d). De ahí resulta la identidad
$$G_{\mathrm{Maxwell}}(z)=\frac{2i q^2 m p\exp[ipd+ip_0(z-d)]}{Q}=i\omega\mu_0^2m\,G_{\mathrm{i}}(-z).$$
## Dos pruebas independientes
En vacío, p = p₀ y m = 1. Para z positivo, la primera expresión que sigue crece cuando p₀ es imaginario positivo. La segunda decae, como exige la radiación saliente.
$$G_{\mathrm{i}}(z)=\frac{q^2\exp(-ip_0 z)}{2\omega\mu_0^2 p_0},\qquad G_{\mathrm{Maxwell}}(z)=\frac{i q^2\exp(ip_0 z)}{2p_0}$$
Además, q²p/Q tiene unidades m⁻¹. Con μ₀ en V·s/(A·m), dividir por ωμ₀² da A²·m/(V²·s). La ecuación (2), con los dipolos de (1), requiere m⁻¹. El factor de la identidad recupera esas unidades.
> Evaluar en −z es una sustitución algebraica, fuera del dominio físico de salida. El artículo no explica esta conversión. La identidad demuestra qué se requiere con nuestras convenciones, sin especular sobre la intención de los autores.

# II | Regularizar el campo del propio hilo
En vacío, el potencial vector de un elemento de corriente uniforme es proporcional a I dℓ exp(ikℓ)/ℓ, donde ℓ es la separación hasta el punto de observación. El factor de proporcionalidad es μ₀/(4π). Como B es el rotacional del potencial, el teorema de Stokes permite calcular el flujo mediante una integral sobre el contorno. Al dividir por I queda la integral de Neumann con retardo.
$$L_a(k)=\frac{\mu_0}{4\pi}\oint\oint\frac{\exp(ik\ell_a)}{\ell_a}\,d\mathbf{l}_1\cdot d\mathbf{l}_2$$
## Dos circunferencias auxiliares
Desplazamos un contorno una distancia axial a, el radio del conductor. Si t es la diferencia angular, el producto de las tangentes aporta r² cos t. Integrar el ángulo común da 2π. La simetría entre t y 2π − t permite integrar hasta π y multiplicar por dos.
$$\ell_a=\sqrt{4r^2\sin^2(t/2)+a^2},\qquad L_a(k)=\mu_0r^2\int_0^\pi\cos t\,\frac{\exp(ik\ell_a)}{\ell_a}\,dt$$
En inductancias.py, neumann usa por defecto k = 0. La separación imita una escala de la sección y permite cotejar la fórmula de hilo delgado. No resuelve la distribución de corriente en el metal.
## Aislar el retardo
La función dinamica resta primero el núcleo estático dentro de la integral, antes de calcular valores numéricos. Entonces se puede tomar a = 0 en la diferencia, con ℓ₀ = 2r sen(t/2).
$$\Delta L_{\mathrm{vac}}=\mu_0 r^2\int_0^\pi\cos t\,\frac{\exp(ik_0\ell_0)-1}{\ell_0}\,dt$$
> La expansión de la exponencial deja i k₀ en el límite del cociente. La función expm1 calcula el numerador con precisión cerca de cero. Sumamos esta corrección una sola vez a L de hilo delgado.

# II | El campo que vuelve a la espira
Cada espira envía campo hacia la placa. Una parte regresa y enlaza flujo con esa misma espira. Para hallar este término diagonal de Z se excita una sola espira con corriente unitaria y se mantiene nula la corriente en la otra. La reacción debida a la corriente de la otra espira entra después por el término mutuo.
## Dos recorridos de vacío
Sea g la distancia a la cara más próxima. Denotemos por Bᵣ la amplitud eléctrica reflejada dividida por la incidente en esa cara. El programa la obtiene restando uno a la traza total para incidencia unitaria. Aquí Bᵣ designa un coeficiente adimensional, distinto de la densidad de flujo magnético.
$$B_{\mathrm{r}}=\frac{u_{\mathrm{cara}}}{U}-1,\qquad A_{\mathrm{vuelta}}=A\,B_{\mathrm{r}}\exp(2ip_0g)$$
Usamos la misma integral de flujo que para M. El emisor y el contorno receptor coinciden, así que ambos discos aportan Dᵣ y J₀(0) vale uno. El viaje a la placa y de regreso sustituye la transmisión por el factor anterior.
$$\Delta L_{\mathrm{ref}}(g)=\frac{i\mu_0}{4\pi}\int_0^\infty\frac{q^3}{p_0}D_r(q)^2 B_{\mathrm{r}}(q)\exp(2ip_0g)\,dq$$
## Qué suma Modos.propia
$$L_{\mathrm{ef}}(g)=L_{\mathrm{delgada}}+\Delta L_{\mathrm{vac}}+\Delta L_{\mathrm{ref}}(g)$$
La fuente usa g = Δ y el detector usa g = z − Δ − d. La simetría de la placa permite emplear la misma reflexión por ambas caras. Al acercarse el detector, se atenúan menos los números de onda altos y cobra importancia la convergencia del corte espectral.
> El resultado depende del modelo local de la placa y de una corriente circular uniforme. No incluye terminales, conductividad finita ni variación de la corriente a lo largo del alambre.

# II | Cómo detectar una red activa
Una red pasiva no entrega potencia neta al exterior para ninguna combinación de excitaciones a esta frecuencia. Con fasores eficaces y corrientes entrantes, la potencia media absorbida se obtiene de la parte real del producto de tensión y corriente conjugada. La daga indica transposición y conjugación.
$$P=\mathrm{Re}(I^\dagger V)=I^\dagger\frac{Z+Z^\dagger}{2}I=\sum_{j=1}^2(|a_j|^2-|b_j|^2)$$
Por tanto, la parte hermítica de Z debe ser semidefinida positiva. En una red recíproca de dos puertos basta comprobar que las dos resistencias diagonales sean no negativas y su producto alcance al menos el cuadrado de la resistencia mutua.
$$R_{11}R_{22}\geq R_{12}^2,\qquad R_{ij}=\mathrm{Re}(Z_{ij})$$
## Qué cambia en simulaciones.py
Escribamos M = M′ + i M″. Al multiplicar por −iω se separan una resistencia mutua y una reactancia con signo.
$$Z_{12}=\omega M''-i\omega M'$$
El modelo reactivo conserva M′ y las autoinductancias estáticas. Usar |M| mezclaría la parte resistiva con la reactancia y perdería su signo. El campo y el flujo se calculan complejos antes de esta aproximación de red.
El modelo mixto conserva M completa con las mismas diagonales. Como R₁₁ = 0, el determinante hermítico vale −(ωM″)² incluso al añadir R al receptor. Si M″ es distinta de cero, alguna excitación extraería potencia espuria.
El modelo dinámico, identificado como dinamico en el código, incorpora las dos correcciones propias y mantiene M compleja. Se vuelve a calcular el autovalor mínimo, pues incluir más términos no garantiza por sí solo la pasividad numérica.
> Recortar |S₂₁| escondería el síntoma. Incluso si esa amplitud es menor que uno, puede fallar el balance de potencia de otra excitación.

# II | Cargar el receptor o reducir su área
La figura 7 modifica una resistencia en serie sin alterar la geometría. Para entender el efecto, sustituimos I₂ = −Z₂₁I₁/(Z₂₂ + Z₀) en la primera ecuación de puerto. Queda una impedancia adicional en la entrada que depende del receptor, incluso cuando no llega ninguna onda del segundo puerto.
$$\left(Z_{11}+Z_0-\frac{Z_{12}Z_{21}}{Z_{22}+Z_0}\right)I_1=2\sqrt{Z_0}\,a_1$$
## Resistencia grande
Si R domina Z₀ y ωL₂ y la corrección de entrada es pequeña frente a |Z₁₁ + Z₀|, la corriente emisora se aproxima al valor sin receptor. La segunda corriente cae como 1/R y con ella disminuye el campo secundario. La ecuación (4) se reduce entonces a
$$S_{21}\simeq\frac{2Z_0 Z_{21}}{(Z_{11}+Z_0)R}=\frac{-2i\omega M Z_0}{(Z_{11}+Z_0)R}.$$
La forma espacial sigue al flujo a través de todo el disco. Para el modelo reactivo se entiende M′ en lugar de M. La aproximación puede fallar junto a la placa si el acoplamiento sigue siendo fuerte.
## Espira pequeña y ecuación (6)
Mesa también considera R = 0 con radio receptor reducido. Si ωL₂ y ω|M| son pequeños frente a Z₀, el segundo factor del denominador es aproximadamente Z₀ y el término mutuo cuadrático se puede omitir. Con la diagonal emisora ideal resulta
$$S_{21}\simeq\frac{2Z_{21}}{Z_{11}+Z_0}=\frac{2i\omega M}{i\omega L_1-Z_0}.$$
> Reducir el radio puede hacer casi uniforme el campo sobre el disco. Solo en ese límite M se aproxima a μ₀πr₂²Hz/I₁. Aumentar R deja intacta el área de integración. Esta distinción separa las figuras 7 y 8 del artículo.
