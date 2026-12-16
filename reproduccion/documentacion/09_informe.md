# A | Pregunta y alcance
## Resumen
¿Por qué dos espiras pueden transmitir la máxima potencia cerca del plano imagen de una lente de metamaterial cuando el campo magnético sin receptor decrece en esa región? Se investigó esta pregunta mediante una reconstrucción numérica de las figuras 4 a 7 de Mesa y colaboradores. Se resolvió el campo de la espira emisora mediante elementos finitos en una representación espectral de Maxwell. La integración del flujo sobre la segunda espira proporcionó el acoplamiento para una red de dos puertos.
Sin resistencia adicional, la red reactiva alcanzó su máximo axial a 7,830 mm de la fuente, cerca del plano imagen de 8 mm. En cambio, la mayor amplitud axial del campo sin detector ocurrió en el extremo de la ventana más próximo a la lente, a 6,4 mm. El máximo de transmisión se explica mediante la adaptación de las antenas. Su magnitud depende del tratamiento de las pérdidas.
## Objetivo y sistema estudiado
Se buscó separar el efecto de la carga del detector de los errores de discretización e integración. A 3 GHz, dos espiras de 5 mm de radio, con conductor de radio 0,2 mm, se situaron paralelas a una placa de espesor d = 4 mm. La fuente está en z = 0 y las caras de la placa en 2 y 6 mm. Se adoptaron vacío exterior, extensión lateral infinita y un medio efectivo homogéneo e isótropo con εᵣ = μᵣ = −1 + 0,001i.
## Referencia principal
F. Mesa, M. J. Freire, R. Marqués y J. D. Baena (2005). Three-dimensional superresolution in metamaterial slab lenses: Experiment and theory. Physical Review B 72, 235117. DOI 10.1103/PhysRevB.72.235117.

# A | Marco teórico
Con fasores eficaces de dependencia temporal exp(−iωt), las ecuaciones de Faraday y Ampère conducen a la ecuación vectorial de onda. Se denotan e = εᵣ, m = μᵣ y k₀ = ω/c.
$$\nabla\times\left(m^{-1}\nabla\times\mathbf{E}\right)-k_0^2 e\mathbf{E}=i\omega\mu_0\mathbf{J}$$
## De la corriente circular al flujo
La corriente uniforme I equivale al borde de un disco de dipolos magnéticos normales de densidad superficial I. La transformada transversal con signo negativo en la exponencial convierte el indicador del disco de radio r en Dᵣ(q) = 2πr J₁(qr)/q, donde q² = kₓ² + kᵧ². Su rotacional excita únicamente la polarización transversal eléctrica. La amplitud espectral u del campo eléctrico tangente y perpendicular al vector de onda transversal satisface
$$\left(\frac{u'}{m}\right)'+\left(k_0^2 e-\frac{q^2}{m}\right)u=-\omega\mu_0 q I D_{r_1}(q)\delta(z).$$
Las primas indican derivación en z. En el vacío de salida, el espectro de Hz es qu/(ωμ₀). La integral angular de Fourier aporta la función de Bessel J₀ y la integración espacial sobre el receptor introduce un segundo factor de disco. A distancia lateral ρ, la inductancia mutua compleja resulta
$$M(\rho,z)=\frac{\mu_0}{2\pi I}\int_0^\infty q J_0(q\rho)D_{r_2}(q)\widetilde{H}_z(q,z)\,dq.$$
## Acoplamiento y adaptación
Con autoinductancias iguales L y acoplamiento reactivo, la red emplea Z₁₁ = −iωL, Z₂₂ = R − iωL y Z₁₂ = Z₂₁ = −iω Re M. Definimos x = ωL/Z₀ e y = ω|Re M|/Z₀. Si R = 0, la ecuación (5) de Mesa implica que la máxima transmisión se alcanza cuando y² = 1 + x². Esta condición sirve como control de la optimización.

# A | Metodología
## Discretización electromagnética
Se resolvió cada modo en la placa con incidencia unitaria. La continuidad de u y de su derivada dividida por m permite eliminar ambos semiespacios de vacío. Se usó la raíz p₀ = √(k₀² − q²) real positiva para propagación e imaginaria positiva para decaimiento. En la coordenada t = (z − 2 mm)/d, U representa el campo dividido por la amplitud incidente. Para cualquier prueba v, integrar por partes conduce a
$$\int_0^1\left[\frac{U'\bar v'}{m}+\left(\frac{q^2d^2}{m}-k_0^2 d^2 e\right)U\bar v\right]dt-ip_0 d\sum_{j=0}^1 U(j)\bar v(j)=-2ip_0 d\bar v(0).$$
Las primas denotan ahora derivadas en t. Se emplearon funciones lineales continuas para U y v, 4096 elementos uniformes y factorización tridiagonal compleja. Para I = 1 A, el salto en la fuente y la propagación exterior dan el campo de salida
$$\widetilde{H}_z(q,z)=\frac{i q^2 I D_{r_1}(q)}{2 p_0}\exp[ip_0(z-d)]U(1).$$
Se aplicó la cuadratura de Gauss-Legendre con 696 nodos radiales, 12 por intervalo y corte d Im(p₀) = 24.
## Red y controles
Se estimó L mediante μ₀r[ln(8r/rₕ) − 2], donde rₕ es el radio del alambre. Se resolvió (Z + Z₀ Id)I = 2√Z₀ a para la excitación de puertos a = (1, 0) en √W y Z₀ = 50 Ω. Se extrajo S₂₁ = −√Z₀ I₂/a₁. Se refinaron los máximos mediante optimización escalar acotada y se comprobaron ambos extremos.
Se compararon seis mallas de 256 a 8192 elementos, dos cuadraturas y controles independientes de vacío, diferencias finitas y transmisión analítica. La referencia se derivó de las interfaces y se cotejó con la ecuación (3) mediante G(z) = iωμ₀²m Gᵢ(−z), donde Gᵢ es la expresión impresa con β₀ = p₀ y β = p. La conversión se dedujo del límite de vacío y las interfaces. La comparación con las figuras publicadas fue visual, sin digitalización.

# B | Conclusiones y alcance físico
## Interpretación de los máximos
La reconstrucción permite distinguir el decaimiento del campo emitido de la adaptación de una pareja de antenas. El flujo integrado sobre el receptor determina el acoplamiento. A 8 mm, sustituirlo por el campo central multiplicado por el área sobreestimó la parte real de la inductancia mutua en un 18,7 %. En la red reactiva hay varias posiciones con transmisión casi unitaria. El máximo axial por sí solo no determina una localización tridimensional única.
La carga de 5000 Ω redujo la corriente inducida y desplazó el máximo reactivo al borde inferior de la ventana. Al incluir el campo reflejado de cada espira y el retardo propio, esa misma carga produjo un máximo interior. Con R = 0, la corrección desplazó el pico axial unos 0,041 mm y redujo su nivel en 4,84 dB. La red que conserva únicamente la disipación mutua resulta incompatible con la pasividad.
## Alcance de la verificación
En la malla principal, la discrepancia máxima de M, normalizada por el máximo de la referencia en 30 posiciones, fue 3,28 × 10⁻⁵. Esta cifra cuantifica el error de discretización con igual cuadratura. La incertidumbre física incluye la respuesta del metamaterial a escalas pequeñas, la distribución real de corriente y las pérdidas de los conductores. Evaluarla exigiría caracterizar la placa y medir las impedancias propias y mutuas de las antenas.
## Referencia bibliográfica
F. Mesa, M. J. Freire, R. Marqués y J. D. Baena (2005). Three-dimensional superresolution in metamaterial slab lenses: Experiment and theory. Physical Review B 72, 235117. DOI 10.1103/PhysRevB.72.235117.
