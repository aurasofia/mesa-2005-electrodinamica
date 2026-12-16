# Medir sin confundir campo y señal

En la figura 2 se prescribe $I_1=1$ A y se calcula $H_z$ sin la receptora. En la figura 6 se fija la onda incidente y se calculan ambas corrientes. En la figura 7 se cambia la resistencia en serie del segundo puerto.

## Tres puntos para defender el resultado

Con la red reactiva y $R=0$, los valores axiales aproximados son

| $z/d$ | $\operatorname{Re} M$ en nH | $S_{21}$ en dB |
|---|---|---|
| 1,6 | 75,42 | −22,39 |
| 1,9574 | 20,89 | 0,00 |
| 2,0 | 18,66 | −2,54 |

La mutua disminuye mientras la transmisión primero sube y luego baja. El acoplamiento cruza el valor de [[04 Adaptación entre puertos]]. La posición de ese cruce se obtiene numéricamente. Otros puntos fuera del eje también pueden cumplir la adaptación.

## ¿Qué hace la carga?

$$
I_2=-\frac{Z_{21}I_1}{R+Z_0-i\omega L_2}.
$$

Con $R$ grande la corriente inducida disminuye y su campo perturba menos al emisor. Si también es pequeña la corrección de impedancia vista por el puerto 1, la curva sigue aproximadamente el flujo de [[03 Del campo al flujo]]. La superficie de integración sigue siendo la misma.

Con $5000\,\Omega$ el máximo de la red reactiva cae en $z/d=1.6$, el límite inferior del barrido. Solo puedo afirmar que es el mayor valor del intervalo explorado.

**Para ensayar.** Comparar `resultados/eje.csv` con `resultados/maximos.csv` y explicar por qué la posición del pico y su nivel tienen sensibilidades diferentes a [[06 Pérdidas y pasividad]].

[[00 Índice]]
