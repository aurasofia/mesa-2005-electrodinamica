"""Máximo numérico de la transmisión de la red de reactancias de Mesa."""
import numpy as np
from scipy.optimize import minimize_scalar
from sistema_dos_puertos import s21_ideal


def buscar_maximo(x, tope=4., paso=0.05):
    """A x=ωL/Z0 fijo, maximiza |S21(x,y)|² para y=ωM/Z0 ≥ 0.

    x, tope inicial y paso aproximado del barrido son adimensionales.
    Se suponen dos antenas idénticas puramente reactivas. La malla
    encierra el máximo y una búsqueda acotada refina su posición.
    Devuelve y óptimo, |S21| óptimo, y inicial y tope final. El tope puede
    crecer más allá de la ventana de dibujo si el máximo cae en el borde.
    """
    if not (np.isfinite([x, tope, paso]).all() and x >= 0 and 0 < paso < tope):
        raise ValueError("Se requiere x ≥ 0 y 0 < paso < tope, todos finitos.")
    # La posición analítica nunca interviene en el intervalo de búsqueda.
    for _ in range(10):
        y = np.linspace(0., tope, 1 + int(np.ceil(tope / paso)))
        j = int(np.argmax(np.abs(s21_ideal(x, y))**2))
        if 0 < j < len(y) - 1:
            break
        tope *= 2
    else:
        raise RuntimeError("No se pudo encerrar el máximo de transmisión.")
    opt = minimize_scalar(lambda v: -abs(s21_ideal(x, v))**2,
                          bounds=(y[j-1], y[j+1]), method="bounded",
                          options={"xatol": 1e-12})
    if not opt.success:
        raise RuntimeError(opt.message)
    return float(opt.x), float(np.sqrt(-opt.fun)), float(y[j]), float(tope)


def curva_maxima(x):
    """Calcula la cresta numérica de |S21| y su control analítico ideal.

    Recibe un vector x=ωL/Z0 y devuelve columnas adimensionales con x,
    y del barrido, tope explorado, y refinado, |S21| refinado, y de
    referencia y error absoluto en y. El valor teórico se calcula al final.
    """
    x = np.asarray(x, float)
    y, modulo, inicial, limite = np.array([buscar_maximo(v) for v in x]).T
    referencia = np.sqrt(1 + x**2)
    return np.column_stack((x, inicial, limite, y, modulo, referencia,
                            np.abs(y - referencia)))
