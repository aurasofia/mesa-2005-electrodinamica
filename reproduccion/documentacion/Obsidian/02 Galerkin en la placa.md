# Galerkin en la placa

Cada componente de [[01 Espira y espectro]] produce una ecuación en el espesor. Llamo $u$ al campo eléctrico TE dividido por la amplitud incidente en la primera cara. Defino $t=(z-\Delta)/d$, $a=1/\mu_r$, $C=(qd)^2/\mu_r-(k_0d)^2\varepsilon_r$ y $P=p_0d$. Aquí $t$ representa posición.

$$
-(au')'+Cu=0,\quad 0<t<1.
$$

Multiplico por la prueba conjugada $v^*$ e integro por partes. La onda incidente y la radiación de salida fijan los términos de las dos caras.

$$
\int_0^1 [au'(v')^*+Cuv^*]\,dt
-iP[u(0)v^*(0)+u(1)v^*(1)]
=-2iP v^*(0).
$$

Con bases lineales y paso $h=1/N$, un elemento aporta

$$
A_e=\frac{a}{h}
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
+\frac{Ch}{6}
\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$

**Ensayo.** Llamo $D$ a una diagonal local y $F$ a una entrada fuera de ella. Con dos elementos, las tres filas quedan

$$
\begin{pmatrix}D-iP&F&0\\ F&2D&F\\0&F&D-iP\end{pmatrix}
\begin{pmatrix}u_0\\u_1\\u_2\end{pmatrix}
=\begin{pmatrix}-2iP\\0\\0\end{pmatrix}.
$$

La primera fila recuerda la fuente. La última incógnita entrega la transmisión eléctrica $T$. Con pérdidas y fronteras abiertas la forma es compleja. La condición variacional impone residuo nulo contra las pruebas elegidas, sin exigir una energía real mínima.

**Dónde comprobarlo.** En `fem_espectral.py`, seguir las funciones `elemento`, `ensamblar` y `resolver_modo`. Después abrir [[03 Del campo al flujo]] y [[07 Qué demuestra la convergencia]].

[[00 Índice]]
