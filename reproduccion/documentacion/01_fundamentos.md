# I | ¿Qué mide la segunda espira?
Una espira emisora conduce corriente alterna en el plano z = 0. Otra, paralela a ella, se mueve al otro lado de una placa. Antes de conectar la segunda podemos preguntar cuánto vale el campo magnético en cada punto. Después de conectarla podemos preguntar qué fracción de la potencia incidente alcanza el segundo puerto. La segunda pregunta exige conocer la corriente que circula por ambas espiras.
## Las cuatro ecuaciones de partida
El campo eléctrico E se mide en V/m y la intensidad magnética H en A/m. D representa desplazamiento eléctrico en C/m² y B, densidad de flujo magnético en tesla. Las divergencias cuentan las fuentes netas dentro de un volumen. Los rotacionales describen la circulación alrededor de un área pequeña.
$$\nabla\cdot\mathbf{D}=\rho_f,\qquad \nabla\cdot\mathbf{B}=0$$
$$\nabla\times\mathbf{E}=-\partial_t\mathbf{B},\qquad \nabla\times\mathbf{H}=\mathbf{J}+\partial_t\mathbf{D}$$
La densidad de carga libre es ρf y la corriente libre por unidad de área es J. La ley de Faraday explica por qué cambia el voltaje en una espira al variar el flujo magnético. La de Ampère y Maxwell explica cómo la corriente inducida vuelve a crear campo.
## Pasar a una frecuencia
A 3 GHz estudiamos el régimen estacionario sinusoidal. Un fasor conserva amplitud y fase. Usaremos valores eficaces (RMS) de modo que una corriente de 1 A eficaz tenga un máximo instantáneo de √2 A.
$$I(t)=\sqrt{2}\,\mathrm{Re}\{I\,\exp(-i\omega t)\},\qquad \omega=2\pi f$$
> Derivar la exponencial equivale a multiplicar por −iω. Esta decisión fija los signos de la onda saliente, de las pérdidas y de la reactancia inductiva.

# I | De Maxwell a la ecuación de onda
Adoptamos relaciones constitutivas locales, lineales e isótropas. D = εE y B = μH en cada punto. Escribimos ε = ε₀e y μ = μ₀m. Las letras e y m representan parámetros relativos adimensionales, posiblemente complejos y diferentes en cada capa. La exponencial se escribe exp para distinguirla de la permitividad relativa.
## Eliminar H sin borrar interfaces
Al reemplazar la derivada temporal por −iω, las dos ecuaciones de rotacional quedan así.
$$\nabla\times\mathbf{E}=i\omega\mu\mathbf{H},\qquad \nabla\times\mathbf{H}=\mathbf{J}-i\omega\varepsilon\mathbf{E}$$
Dividimos la primera por iωμ para obtener H. En la segunda sustituimos H y multiplicamos por iω. El producto de iω por −iω da +ω². Al llevar ese término a la izquierda y multiplicar por μ₀ obtenemos la forma relativa.
$$\nabla\times\left(\frac{1}{m}\nabla\times\mathbf{E}\right)-k_0^2 e\mathbf{E}=i\omega\mu_0\mathbf{J}$$
Aquí k₀ = ω√(ε₀μ₀) = ω/c. El segundo rotacional actúa también sobre 1/m. Extraerlo de la derivada en una interfaz alteraría las condiciones físicas que debe cumplir la solución.
## Qué ocurre dentro de una capa
Con parámetros constantes y sin carga libre, la ley de Gauss da divergencia eléctrica nula si ε es distinta de cero. Además, el doble rotacional es el gradiente de la divergencia menos el laplaciano vectorial. En ausencia de corriente queda la ecuación de Helmholtz.
$$\nabla^2\mathbf{E}+k_0^2 em\,\mathbf{E}=0$$
> En vacío, λ₀ = c/f ≈ 99,93 mm y k₀ ≈ 62,88 rad/m. El espesor de 4 mm representa solo el 4 % de una longitud de onda.

# I | Fase, energía y refracción negativa
Un metamaterial se construye con una estructura pequeña respecto de las escalas que se quiere describir. Aquí la sustituimos por una placa homogénea e infinita lateralmente. Tomamos e = m = −1 + 0,001i a la frecuencia de trabajo. Las partes reales negativas indican que la respuesta en fase de D y B se opone a E y H, respectivamente.
## Cómo elegir el sentido físico de la onda
La energía que atraviesa una superficie por unidad de tiempo y área se obtiene del vector de Poynting medio. El asterisco indica conjugación compleja. La convención RMS ya incorpora el promedio del cuadrado de la sinusoide.
$$\langle\mathbf{S}\rangle=\mathrm{Re}(\mathbf{E}\times\mathbf{H}^*),\qquad \mathbf{H}=\frac{\mathbf{k}\times\mathbf{E}}{\omega\mu}$$
La segunda igualdad se deduce de Faraday para una onda plana con dependencia espacial exp(i k·r). Para k real, campo transversal y material sin pérdidas, el producto triple reduce el flujo medio a
$$\langle\mathbf{S}\rangle=\frac{|\mathbf{E}|^2}{\omega\mu}\mathbf{k}.$$
Si μ es negativa, el flujo de energía y la dirección de avance de la fase son opuestos. La interfaz conserva la componente tangencial de k. Así, al entrar desde vacío, la componente tangencial del flujo cambia de sentido y la energía sigue avanzando hacia el interior. Esta es la refracción negativa en el límite ideal.
## Pérdidas y alcance del modelo
$$\frac{dP_{\mathrm{abs}}}{dV}=\omega\left(\mathrm{Im}(\varepsilon)|\mathbf{E}|^2+\mathrm{Im}(\mu)|\mathbf{H}|^2\right)$$
Esta densidad local de potencia disipada, en W/m³, es positiva con los signos elegidos. Para una placa real se necesitarían la dispersión en frecuencia y el tamaño de celda para evaluar hasta qué escala espacial sirve el modelo efectivo.

# I | ¿Adónde van los detalles pequeños?
Imagina un patrón sinusoidal sobre un plano transversal. Su periodo Λ fija un número de onda q = 2π/Λ. En vacío la suma de los cuadrados de las componentes del vector de onda vale k₀². La componente longitudinal p₀ queda determinada por q.
$$p_0^2=k_0^2-q^2,\qquad \exp(i p_0 z)=\exp(-\alpha z)\quad \mathrm{si}\quad p_0=i\alpha$$
Para q menor que k₀, p₀ es real y la onda viaja. Si q supera k₀, tomamos α = √(q² − k₀²) positiva. La amplitud decae al alejarse de la fuente. Esta componente se llama evanescente. En vacío, por sí sola tiene flujo medio normal nulo porque los campos tangenciales están en cuadratura. La interferencia de dos componentes opuestas sí puede transportar potencia normal.
## Un cálculo de orden de magnitud
Para Λ = 5 mm obtenemos q ≈ 1257 rad/m y α ≈ 1255 m⁻¹. Al recorrer 2 mm de vacío queda alrededor del 8 % de la amplitud. Al recorrer 4 mm queda menos del 1 %.
$$\exp(-1255\times 0{,}002)\simeq 0{,}081,\qquad \exp(-1255\times 0{,}004)\simeq 0{,}0066$$
La formación de imágenes a gran distancia pierde estas frecuencias espaciales. Incluso si se captaran todas las ondas propagantes, el mayor q sería k₀. Un sistema con apertura limitada captura todavía menos. Este límite de banda explica el origen del límite de difracción.
> Superresolver exige recuperar información espacial que desaparecería en esa observación lejana. El diámetro de las espiras, 10 mm, equivale aproximadamente a λ₀/10 en nuestro caso.

# I | La lente y el plano imagen
La primera cara está en Δ = 2 mm y la segunda en Δ + d = 6 mm. El plano ideal está en 2d = 8 mm. Una componente que llega allí atravesó dos espacios de vacío de 2 mm y una placa de 4 mm. La lente perfecta de Pendry compensaría la fase de propagación y también la atenuación exterior de las componentes evanescentes.
$$\exp(-\alpha\Delta)\,\exp(\alpha d)\,\exp[-\alpha(d-\Delta)]=1$$
## Por qué puede aumentar la amplitud
Un modo superficial está localizado cerca de una interfaz y decae al alejarse de ella. Para una onda TE, con campo eléctrico paralelo a las caras, supongamos campos proporcionales a exp(α₀z) a la izquierda y exp(−α₁z) a la derecha de una interfaz en cero. La continuidad de E tangencial iguala sus amplitudes. La continuidad de H tangencial exige
$$\alpha_0+\frac{\alpha_1}{m}=0.$$
Con m = −1 y α₀ = α₁ la condición se cumple. En la placa hay dos interfaces que interactúan. La excitación de sus modos puede producir campos intensos junto a las caras. Las pérdidas limitan esa respuesta. El aumento de amplitud evanescente es compatible con la pasividad.
## Dos nociones de resolución
Más allá de la salida, desplazar la observación una distancia h multiplica cada componente evanescente por exp(−αh). Las más finas cambian antes. Una imagen transversal estrecha puede, por tanto, coexistir con una disminución del campo en dirección longitudinal.
> Para localizar la fuente en profundidad, Mesa y colaboradores estudian el máximo de transmisión entre dos espiras de geometría conocida. La forma del receptor es parte de la medición.

# II | Fourier en dos coordenadas
Sea ρ = (x,y) la posición lateral y q el módulo del vector transversal kₜ = (kₓ,kᵧ). Es el mismo número de onda que se suele escribir kρ o k transversal. Una transformada de Fourier expresa un patrón complejo como suma continua de ondulaciones planas. La transformada directa proyecta sobre una ondulación dada. La inversa reúne todas las contribuciones con su fase.
$$\widetilde{F}(\mathbf{k}_t,z)=\int_{\mathbb{R}^2} F(\boldsymbol{\rho},z)\exp(-i\mathbf{k}_t\cdot\boldsymbol{\rho})\,d^2\rho$$
$$F(\boldsymbol{\rho},z)=\frac{1}{(2\pi)^2}\int_{\mathbb{R}^2}\widetilde{F}(\mathbf{k}_t,z)\exp(i\mathbf{k}_t\cdot\boldsymbol{\rho})\,d^2 k_t$$
Cada coordenada inversa aporta un factor 1/(2π). Así aparece 1/(4π²) en la ecuación (2) de Mesa. El diferencial de área directa tiene unidades m² y el inverso, m⁻². Por ejemplo, el espectro de H se expresa en A·m y al reconstruir se recuperan A/m.
## Por qué basta resolver en z
Para transformar una derivada en x, integramos por partes. El término de frontera se anula para un campo localizado, o se interpreta la identidad mediante distribuciones. Al derivar la exponencial aparece −ikₓ y el signo de la integración por partes lo invierte.
$$\partial_x\mapsto ik_x,\quad \partial_y\mapsto ik_y,\quad \nabla_t^2\mapsto -(k_x^2+k_y^2)=-q^2$$
Como e y m solo dependen de z, su producto con un campo se transforma manteniendo los mismos e(z) y m(z). Por ello las distintas ondas transversales no se mezclan. El conjunto de todas sus amplitudes constituye el espectro angular.
> Cada problema diferencial conserva el parámetro q. Recuperar x e y requiere después la integral inversa. Una placa con bordes laterales destruiría esta separación exacta.

# II | La espira como disco de dipolos
Orientamos la espira de modo que la corriente positiva circule en sentido antihorario vista desde +z. Una pequeña espira de área dA tiene momento magnético I dA normal al plano. Si dividimos el disco en celdas con esa misma corriente, los tramos interiores compartidos se cancelan por circular en sentidos opuestos. Solo queda corriente en el contorno.
## Dar contenido matemático a la ecuación (1)
La densidad superficial de momento magnético es I, en amperios, dentro del disco y cero fuera. Usamos su indicador χ, que vale uno dentro y cero fuera. La delta en z concentra esa capa en el plano fuente. Es una representación de la corriente impuesta.
$$\mathbf{M}_{\mathrm{eq}}=\hat{\mathbf{z}} I\chi_{r_1}(\rho)\delta(z),\qquad \mathbf{J}=\nabla\times\mathbf{M}_{\mathrm{eq}}$$
En coordenadas cilíndricas, la componente azimutal del rotacional es −∂Mz/∂ρ, donde Mz es la componente vertical. La derivada de χ es una delta negativa en el borde. Recuperamos exactamente la espira filamentaria, con corriente por unidad de área en A/m².
$$\mathbf{J}=\hat{\boldsymbol{\phi}} I\,\delta(\rho-r_1)\delta(z)$$
## La orientación en el espectro
Sea z el vector unitario normal al disco. Para q positivo definimos los unitarios t = kₜ/q y s = z × t. Al transformar el rotacional, la parte transversal vale i q t × z = −i q s. Si Dᵣ es la transformada del indicador circular, resulta
$$\widetilde{\mathbf{J}}=-i q I D_{r_1}(q)\delta(z)\,\hat{\mathbf{s}}.$$
> La fuente queda perpendicular al plano formado por el vector transversal y el eje z. El factor q anula el modo uniforme en el origen del espectro.

# II | Bessel aparece al integrar un disco
Tomemos un disco de radio r. Podemos elegir el eje angular en la dirección de kₜ porque rotar el disco deja su forma inalterada. Un punto a distancia s del centro forma ángulo φ con ese eje, de modo que el producto escalar en la exponencial es qs cos φ. El área elemental es s ds dφ.
$$D_r(q)=\int_0^r s\,ds\int_0^{2\pi}\exp(-iqs\cos\phi)\,d\phi$$
## Un promedio de ondas planas
El promedio angular de esta exponencial define la función de Bessel J₀. Las partes imaginarias se cancelan entre ángulos opuestos. Por eso la transformada del disco centrado es real. Para evaluar la integral restante hacemos t = qs y usamos la identidad de derivación de Bessel.
$$D_r(q)=\frac{2\pi}{q^2}\int_0^{qr}tJ_0(t)\,dt,\qquad \frac{d}{dt}[tJ_1(t)]=tJ_0(t)$$
El extremo inferior vale cero. Evaluar el superior y cancelar un factor q da el resultado buscado. Para q pequeño se puede usar la expansión J₁(t) = t/2 − t³/16 + términos de quinto orden y superiores.
$$D_r(q)=\frac{2\pi r J_1(qr)}{q},\qquad D_r(q)\simeq\pi r^2\left(1-\frac{q^2 r^2}{8}\right)$$
## Una comprobación sin cálculo especial
En q = 0 la exponencial de la definición vale uno en todo el disco. La integral tiene que devolver el área. Para r = 5 mm se obtiene 7,854 × 10⁻⁵ m². Esta prueba detecta tanto un factor 2π perdido como una conversión incorrecta de milímetros.
> Los cambios de signo de J₁ son físicos. Tomar el valor absoluto del espectro antes de sumarlo destruiría las cancelaciones entre distintas ondas.

# II | Separar TE y TM desde Maxwell
En la base perpendicular (t, s, z) la derivada espectral es i q t + z ∂/∂z. Como los materiales son escalares y estratificados, los rotacionales conectan dos grupos cerrados de componentes. El grupo transversal eléctrico respecto a z (TE) contiene E en s y H en t y z. El transversal magnético (TM) contiene H en s y E en t y z. Solo el primero recibe la corriente del disco. Al no imponer ninguna otra onda entrante, la solución TM es nula.
## Faraday da el campo buscado
Escribamos u para el espectro eléctrico en s y usemos prima para derivar en z. El rotacional de u s vale i q u z − u′ t. Dividiendo por iωμ obtenemos las dos componentes magnéticas.
$$\widetilde{H}_t=\frac{i u'}{\omega\mu_0 m},\qquad \widetilde{H}_z=\frac{q u}{\omega\mu_0 m}$$
## Ampère da la ecuación que se discretiza
La componente s del rotacional de H se obtiene derivando H tangencial en z y restando i q veces H longitudinal. Igualamos esa combinación a la corriente total, incluida la de desplazamiento.
$$\frac{i}{\omega\mu_0}\left[\left(\frac{u'}{m}\right)'-\frac{q^2}{m}u\right]=\widetilde{J}_s-i\omega\varepsilon_0 e u$$
Multiplicamos por −iωμ₀, usamos k₀² = ω²ε₀μ₀ y pasamos el término eléctrico a la izquierda. Al sustituir la fuente aparecen dos factores −i cuyo producto es −1.
$$\left(\frac{u'}{m}\right)'+\left(k_0^2 e-\frac{q^2}{m}\right)u=-\omega\mu_0 q I D_{r_1}(q)\delta(z)$$
> La incógnita u tiene unidades V·m. Cada término de la ecuación vale V/m. En el vacío del detector se usa m = 1 al reconstruir H longitudinal.

# II | Saltos y radiación saliente
Denotemos por [F] el valor de F justo a la derecha menos el de la izquierda. Sin corriente magnética superficial, el campo eléctrico tangencial permanece continuo. Integrar la ecuación diferencial entre ambos lados de un plano infinitamente delgado anula los términos acotados. Sobrevive el salto del flujo u′/m, y la integral de la delta vale uno en la fuente.
$$[u]=0,\qquad [u'/m]_{\mathrm{caras}}=0,\qquad [u'/m]_0=-\omega\mu_0 q I D_{r_1}$$
Así se conserva H tangencial en las caras. El campo B normal también es continuo, pues su espectro es qu/ω. En cambio, H normal puede saltar si cambia μ.
## La fuente en el vacío exterior
Para la onda directa tomamos A exp(i p₀|z|). A la derecha su derivada en cero es i p₀ A y a la izquierda vale −i p₀ A. Igualando la diferencia al salto impuesto obtenemos la amplitud incidente. El campo reflejado por la placa es regular a través del plano fuente y deja intacto ese salto.
$$A=\frac{i\omega\mu_0 q I D_{r_1}}{2p_0},\qquad U=A\exp(i p_0\Delta)$$
A la entrada se suman una amplitud conocida U que avanza y una reflejada que retrocede. En la salida solo hay onda saliente. Eliminar esas amplitudes exteriores da las condiciones exactas sobre los flujos interiores.
$$\frac{u'(\Delta)}{m}+i p_0 u(\Delta)=2i p_0 U,\qquad \frac{u'(\Delta+d)}{m}=i p_0 u(\Delta+d)$$
> Elegir p₀ real positivo o imaginario positivo garantiza propagación saliente o decaimiento. En q = k₀ el factor 1/p₀ requiere un límite al integrar. La combinación p₀U sí permanece finita para el salto considerado.

# II | Referencia por suma de reflexiones
Para comprobar el cálculo numérico podemos resolver el problema por ondas planas. Definimos p² = k₀²em − q². Para la onda que avanza en la placa con pérdidas elegimos Im(p) positiva. Con ambos parámetros próximos a −1, la parte real de p es negativa. La segunda onda se construye con el signo opuesto.
## Una cara y luego dos
Llamemos Y₀ = p₀ y Y = p/m a las admitancias TE multiplicadas por ωμ₀. Para incidencia unitaria, la continuidad eléctrica da 1 + r = t y la magnética da Y₀(1 − r) = Yt. Resolviendo y luego invirtiendo el lado de incidencia se obtiene
$$t_{01}=\frac{2Y_0}{Y_0+Y},\qquad t_{10}=\frac{2Y}{Y_0+Y},\qquad r_{10}=\frac{Y-Y_0}{Y_0+Y}.$$
Si C es la amplitud hacia delante dentro de la primera cara, recibe el aporte directo y el que vuelve tras dos reflexiones. Esta igualdad algebraica sirve incluso cuando la serie geométrica formal diverge.
$$C=t_{01}U+r_{10}^2\exp(2ipd)C,\qquad T=\frac{t_{10}\exp(ipd)C}{U}$$
Despejamos C y multiplicamos numerador y denominador de T por (Y + Y₀)²m². El resultado relaciona la amplitud eléctrica de salida con la incidente sobre la primera cara.
$$T=\frac{4m p_0 p\exp(ipd)}{(p+mp_0)^2-(p-mp_0)^2\exp(2ipd)}$$
En vacío se cumple p = p₀ y T = exp(i p₀d). La expresión evita exponenciales crecientes en la placa al usar Im(p) positiva. Un denominador pequeño indica que una variación leve de los parámetros puede alterar mucho la respuesta.
> T pertenece a la validación. El sistema de Galerkin calcula primero u/U con incidencia unitaria. La amplitud de salida física se recupera multiplicando su último valor nodal por U.

# II | Del espectro al flujo recibido
En vacío, a la derecha de la placa, multiplicamos la amplitud de salida por exp[i p₀(z − Δ − d)] y por q/(ωμ₀) para obtener el espectro de Hz. Si usamos la referencia T, la fase de entrada aporta otra distancia Δ. La distancia total recorrida en vacío es z − d.
$$\widetilde{H}_z=I D_{r_1}G,\qquad G(q,z)=\frac{i q^2}{2p_0}T\exp[i p_0(z-d)]$$
G es el campo espectral por unidad de momento magnético y tiene dimensión m⁻¹. Para la solución numérica se conserva directamente el espectro calculado. La inversión de Fourier se simplifica al pasar a coordenadas polares en el espectro. El diferencial es q dq dφ y la integral angular da 2πJ₀. Así se elimina una integral completa antes de la cuadratura. Esta integral radial es una transformada de Hankel de orden cero con la normalización indicada.
$$H_z(\rho,z)=\frac{1}{2\pi}\int_0^\infty q J_0(q\rho)\,\widetilde{H}_z(q,z)\,dq$$
## Integrar sobre la segunda espira
En el disco receptor, cada punto es su centro más un desplazamiento local. La exponencial de Fourier se separa en dos factores. El del centro se conserva y la integral del local es D del receptor, por simetría del disco. Multiplicamos por μ₀ para convertir H en B y dividimos el flujo por I.
$$M(\rho,z)=\frac{\mu_0}{2\pi I}\int_0^\infty q J_0(q\rho) D_{r_2}(q)\widetilde{H}_z(q,z)\,dq$$
> El resultado tiene unidades Wb/A, es decir, henrios. Sustituir D del receptor por su área presupone que qr₂ es pequeño para todo el espectro relevante. Las componentes evanescentes de esta lente incumplen esa condición.

# II | Autoinductancia y dos puertos
Una espira que conduce I enlaza flujo propio LI. La integral de un filamento sobre sí mismo diverge porque la distancia entre dos tramos vecinos tiende a cero. El radio del alambre a proporciona una escala física. Para una espira circular delgada con corriente superficial y campo cuasiestático, la aproximación externa de primer orden es
$$L\simeq\mu_0 r[\ln(8r/a)-2].$$
Con r = 5 mm y a = 0,2 mm, el argumento del logaritmo es 200. El factor μ₀r vale 6,283 nH. Multiplicarlo por ln(200) − 2 da 20,72 nH. Así ωL/Z₀ ≈ 7,81, cerca del valor 8 indicado por Mesa. La estimación omite la reactancia dinámica y la modificación del campo propio por la placa.
## De flujo a voltaje
La fuerza electromotriz inducida es −dΦ/dt. La caída de tensión que la compensa tiene signo opuesto. Definimos corrientes entrantes en ambos puertos y elegimos normales paralelas. Con Φ₁ = L₁I₁ + MI₂ y Φ₂ = MI₁ + L₂I₂, la relación V = ZI da
$$Z_{11}=-i\omega L_1,\quad Z_{22}=R-i\omega L_2,\quad Z_{12}=Z_{21}=-i\omega M.$$
La reciprocidad corresponde a intercambiar emisor y receptor manteniendo el medio. La resistencia R se encuentra en serie con la segunda espira. El puerto adaptado de impedancia Z₀ impone V₂ = −Z₀I₂. Al sustituir se obtiene
$$I_2=-\frac{Z_{21}}{Z_{22}+Z_0}I_1.$$
> Una carga grande limita la corriente inducida y con ello su campo secundario. Al tender R a infinito el voltaje en circuito abierto puede seguir siendo apreciable aunque la potencia entregada al puerto tienda a cero.

# II | De las ondas de puerto al máximo
Para Z₀ real e igual en ambos puertos, las amplitudes de las ondas incidentes y salientes tienen unidades de raíz de vatio. Sus módulos al cuadrado representan potencias con fasores eficaces.
$$a=\frac{V+Z_0 I}{2\sqrt{Z_0}},\qquad b=\frac{V-Z_0 I}{2\sqrt{Z_0}}$$
Al sustituir V = ZI resulta (Z + Z₀ Id)I = 2√Z₀ a. Id representa la identidad de dos por dos. El programa resuelve este sistema con a₁ = 1 y a₂ = 0. Después recupera b = a − √Z₀ I. Para verificarlo a mano, el inverso de una matriz de dos por dos tiene entrada inferior izquierda −Z₂₁ dividida por el determinante. Así b₂/a₁ da la ecuación (4) y, con R = 0 e iguales inductancias, la (5).
$$S_{21}=\frac{2Z_0 Z_{21}}{(Z_{11}+Z_0)(Z_{22}+Z_0)-Z_{12}Z_{21}}=\frac{2i\omega M Z_0}{\omega^2(L^2-M^2)+2i\omega L Z_0-Z_0^2}$$
## Verificar el máximo de la figura 5
Para M real ponemos x = ωL/Z₀ e y = ω|M|/Z₀. Al tomar módulo al cuadrado y completar el cuadrado aparece una diferencia que mide la desadaptación.
$$|S_{21}|^2=\frac{4y^2}{(1-x^2+y^2)^2+4x^2}=\frac{4y^2}{4y^2+(1+x^2-y^2)^2}$$
La transmisión alcanza uno exactamente si y = √(1 + x²). Para x = 3 se requiere y ≈ 3,162, fuera del recuadro original. Para x ≈ 7,81 resulta |M|/L ≈ 1,008. Esta cercanía a la unidad explica el criterio aproximado de adaptación.
> El máximo se dedujo para reactancias puras. Con M compleja o una carga en serie hay que volver al sistema completo. La localización espacial del máximo la determina el flujo calculado.
