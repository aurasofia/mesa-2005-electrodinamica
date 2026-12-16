# Adaptación entre puertos

Las figuras 4 y 5 estudian una red de dos puertos a frecuencia fija. Los ejes $x=|X_{11}|/Z_0$ e $y=|X_{12}|/Z_0$ representan reactancias normalizadas. En estas dos figuras $x$ e $y$ carecen de unidades espaciales.

Con corrientes entrantes, ondas eficaces y referencias de $50\,\Omega$, resuelvo

$$
(Z+Z_0\mathbf 1)\mathbf I=2\sqrt{Z_0}\,\mathbf a,\qquad
\mathbf b=\frac{Z\mathbf I-Z_0\mathbf I}{2\sqrt{Z_0}}.
$$

Aquí $\mathbf 1$ es la matriz identidad. Excito el puerto 1 con $a_1=1\sqrt{\mathrm W}$ y fijo $a_2=0$. Entonces $S_{21}=b_2/a_1$.

## Prueba independiente del óptimo

En la red simétrica ideal, el módulo al cuadrado de la ecuación (5) se ordena así.

$$
|S_{21}|^2=\frac{4y^2}{4y^2+(1+x^2-y^2)^2}.
$$

La transmisión llega a uno cuando el segundo sumando del denominador se anula. Por tanto $y_*=\sqrt{1+x^2}$. Con $x=3$ obtengo $\sqrt{10}\approx3.1623$. Si corto la búsqueda en 3, dejo fuera el máximo. `optimizacion.py` barre primero hasta 4 y luego refina numéricamente con dos vecinos.

Cuando $x$ es grande, $y_*-x=1/(y_*+x)$ se hace pequeño. Así entiendo el criterio aproximado $M\approx L$. Es una condición de red para una frecuencia. La realizabilidad en una banda requeriría estudiar la dispersión.

La conexión con [[03 Del campo al flujo]] conduce a [[05 Medir sin confundir campo y señal]]. Las pérdidas cambian esta lectura en [[06 Pérdidas y pasividad]].

[[00 Índice]]
