"""Dos puertos recíprocos con corrientes entrantes y fasores RMS, exp(-iωt)."""
import numpy as np


def resolver(z11, z12, z22, z0=50., a1=1., a2=0.):
    """Resuelve (Z + Z0 Id) I = 2 sqrt(Z0) a con V = Z I.

    z11, z12=Z21, z22 son impedancias complejas (Ω) y z0 es la referencia
    real positiva común (Ω). Las ondas incidentes a1,a2 se miden en √W.
    Los argumentos admiten escalares o arreglos compatibles por difusión.
    Devuelve I (A), V (V) y b (√W), con eje final [puerto 1, puerto 2].
    La reciprocidad se presupone, la pasividad depende de la Z suministrada.
    Con a=(1,0), b[...,1] es S21. No se recorta ninguna amplitud.
    """
    z11, z12, z22, z0, a1, a2 = np.broadcast_arrays(z11, z12, z22, z0, a1, a2)
    if np.iscomplexobj(z0) or np.any(z0 <= 0) or not np.all(np.isfinite(z0)):
        raise ValueError("Z0 debe ser real, positiva y finita.")
    Z = np.empty(z11.shape + (2, 2), dtype=complex)
    Z[..., 0, 0], Z[..., 1, 1] = z11, z22
    Z[..., 0, 1] = Z[..., 1, 0] = z12
    a = np.stack((a1, a2), axis=-1)
    raiz = np.sqrt(z0)[..., None]
    # Un segundo miembro columna explícito funciona en NumPy 1.x y 2.x.
    A = Z + z0[..., None, None] * np.eye(2)
    I = np.linalg.solve(A, (2 * raiz * a)[..., None])[..., 0]
    V = (Z @ I[..., None])[..., 0]
    b = (V - z0[..., None] * I) / (2 * raiz)
    return I, V, b


def s21_ideal(x, y, z0=50.):
    """Obtiene S21 complejo por solución lineal para las figuras 4 y 5.

    x=ωL/Z0 e y=ωM/Z0 son escalares o arreglos adimensionales. Dos espiras
    idénticas y reactivas, Z11=Z22=-i Z0 x y Z12=-i Z0 y, referencia z0 (Ω).
    Es una exploración de reactancias a una frecuencia, sin resolver Maxwell.
    """
    return resolver(-1j*z0*x, -1j*z0*y, -1j*z0*x, z0)[2][..., 1]


def ecuacion_5(x, y):
    """Referencia de Mesa (5), sólo para contrastar la red ideal.

    Para x=ωL/Z0 e y=ωM/Z0 reales y adimensionales, sin pérdidas y L1=L2,
    devuelve S21 complejo tras dividir numerador y denominador por Z0².
    """
    return 2j*y / (x**2 - y**2 + 2j*x - 1)
