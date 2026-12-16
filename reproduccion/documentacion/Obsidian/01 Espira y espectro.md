# Espira y espectro

Trazo el eje $z$ en milímetros. Marco el centro de la espira emisora en 0, las caras de la placa en 2 y 6 y el plano imagen ideal en 8. Ambas espiras tienen radio de 5 mm. A 3 GHz la longitud de onda en el vacío es de casi 100 mm.

## Por qué basta una polarización

Uso fasores con $\exp(-i\omega t)$. La espira se puede construir sumando lazos diminutos sobre un disco. Las corrientes interiores se cancelan entre vecinos y la del borde sobrevive. Esta es la distribución de dipolos de la ecuación (1).

La corriente circula en el plano y no acumula carga en el modelo uniforme. Su transformada es perpendicular al vector lateral $\mathbf q=(k_x,k_y)$ y a $\hat{\mathbf z}$. Así excita TE respecto a $z$, con campo eléctrico lateral y campo magnético que sí tiene componente longitudinal.

$$
q=\sqrt{k_x^2+k_y^2},\qquad k_0=\omega/c,\qquad p_0^2=k_0^2-q^2.
$$

En el vacío de salida cada onda lleva el factor $\exp(ip_0 z)$ salvo una constante de amplitud y fase. Para $q<k_0$ tomo $p_0>0$. Para $q>k_0$ tomo $p_0=i\alpha$ con $\alpha>0$.

**Cálculo de bolsillo.** Con $q=1900$ rad/m, recorrer 2 mm de vacío multiplica la amplitud por $\exp(-0.002\alpha)\approx0.0224$. Esto explica por qué importa tanto lo que sucede en las interfaces.

La placa responde por separado a cada $q$ en [[02 Galerkin en la placa]]. La suma de los aportes se explica en [[03 Del campo al flujo]].

[[00 Índice]]
