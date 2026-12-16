# Qué demuestra la convergencia

Quiero separar cuatro preguntas. En cada ensayo cambio una aproximación y mantengo las demás.

1. **¿Resuelvo bien la placa?** En `resultados/malla.csv` comparo [[02 Galerkin en la placa]] con la referencia continua usando la misma cuadratura. Para la inductancia mutua, al pasar de 2048 a 4096 elementos, el error relativo global en los puntos de control baja de $1.31\times10^{-4}$ a $3.28\times10^{-5}$.
2. **¿Integro bien?** En `resultados/cuadratura.csv` reviso el error al cambiar los puntos por panel. Las sustituciones separan ondas propagantes y evanescentes y evitan evaluar el punto rasante.
3. **¿Dónde termino la integral?** En `resultados/corte.csv` miro el límite $s_{\max}$ para $s=d\sqrt{q^2-k_0^2}$. La reacción propia del detector cerca de la placa converge más despacio que la transmisión. Por eso el control dinámico amplía el corte de 24 a 60.
4. **¿Se ve bien el máximo?** En `resultados/muestreo_mapa.csv` cambia la cuadrícula donde observo el resultado. El refinamiento axial del máximo se hace por separado.

## Ejercicio de orden observado

$$
p=\frac{\log(E_N/E_{2N})}{\log 2},\qquad
E_N=\frac{\max |M_N-M_{\rm ref}|}{\max|M_{\rm ref}|}.
$$

Con los datos anteriores obtengo $p\approx2$. La posición de un máximo puede converger a otro ritmo. Una malla muy fina tampoco corrige una elección deficiente de impedancias como la de [[06 Pérdidas y pasividad]].

La comparación cuantitativa se hace con soluciones de control. Las gráficas del artículo se comparan visualmente. El experimento de la figura 9 emplea una lente magnetoinductiva diferente.

[[00 Índice]]
