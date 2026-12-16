# Pérdidas y pasividad

Con $e^{-i\omega t}$ escribo $M=M'+iM''$. La impedancia mutua es

$$
Z_{12}=-i\omega M=\omega M''-i\omega M'.
$$

El primer término puede cambiar la potencia. Para cualquier combinación de corrientes eficaces la parte hermítica de la matriz debe cumplir

$$
P_{\rm abs}=\mathbf I^\dagger \frac{Z+Z^\dagger}{2}\mathbf I\geq 0.
$$

## Cómo detectar un problema antes de graficar

Si conservo $M''$ pero omito todas las resistencias propias, la matriz de disipación solo tiene elementos fuera de la diagonal. Sus autovalores son $\pm|\omega M''|$. Si $M''\ne0$, una combinación de corrientes produciría energía espuria.

| Modelo | Tratamiento | Pico axial con $R=0$ |
|---|---|---|
| Reactivo | $M'$ y propias estáticas reales | 0 dB |
| Mixto | $M$ compleja y propias estáticas reales | +0,33 dB |
| Dinámico | $M$ compleja, radiación y respuesta reflejada en cada propia | −4,84 dB |

El modelo mixto expone la inconsistencia. El dinámico añade mecanismos físicos, pero mantiene la idealización de espiras uniformes frente a una placa infinita. La cifra calculada depende de esas hipótesis.

Una componente evanescente aislada en vacío tiene flujo medio normal nulo. La prueba de potencia de [[04 Adaptación entre puertos]] se refiere a ondas de puerto. Aplicarla a la amplitud de un único armónico evanescente daría un diagnóstico incorrecto.

**En el CSV.** Revisar `autovalor_min_ohm` en `resultados/fig7.csv`. Para relacionar el análisis con la medida, volver a [[05 Medir sin confundir campo y señal]].

[[00 Índice]]
