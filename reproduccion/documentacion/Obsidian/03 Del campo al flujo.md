# Del campo al flujo

En el vacío, la ley de Faraday da $\widetilde H_z=q\widetilde E_s/(\omega\mu_0)$ con la dirección TE elegida. Para reconstruir el campo de una espira interviene la transformada del disco. La suma angular de las fases da $2\pi J_0$.

$$
D_r(q)=2\pi\int_0^r \rho J_0(q\rho)\,d\rho
=\frac{2\pi r J_1(qr)}{q},\qquad D_r(0)=\pi r^2.
$$

Tomo $T(q)$ de [[02 Galerkin en la placa]]. Si $\rho$ es el desplazamiento lateral del centro receptor y $z$ está después de la placa, la inductancia mutua queda

$$
M(\rho,z)=\frac{i\mu_0}{4\pi}\int_0^\infty
\frac{q^3}{p_0}D_{r_1}(q)D_{r_2}(q)T(q)
e^{ip_0(z-d)}J_0(q\rho)\,dq.
$$

$D_{r_1}$ representa la fuente. $D_{r_2}$ integra el campo sobre toda la receptora. Al retirar $\mu_0 D_{r_2}$ del integrando recupero $H_z/I_1$. El exponente contiene la suma de los dos recorridos en vacío.

**Compruebo las unidades.** $q^3 dq/p_0$ aporta $\mathrm{m}^{-3}$ y los discos aportan $\mathrm{m}^4$. La permeabilidad multiplica por H/m y el resultado se expresa en henrios.

**Error fácil de cometer.** En $z=8$ mm y sobre el eje, usar solo el campo central da 22,15 nH para la parte real. La integral completa da 18,66 nH. Eso cambia incluso el lado del óptimo en [[04 Adaptación entre puertos]].

Los cálculos están en `espectro_angular.py`, dentro de `Modos.evaluar`. Para revisar el efecto sobre el detector, ver [[05 Medir sin confundir campo y señal]].

[[00 Índice]]
