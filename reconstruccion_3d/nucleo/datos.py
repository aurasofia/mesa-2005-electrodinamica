"""Tablas y métricas comunes. Sin acceso al solucionador de referencia."""
import csv
import numpy as np


def tabla(dest, nombre, encabezado, filas):
    """Escribe CSV sin redondear en dest. Unidades indicadas en encabezado."""
    with (dest/(nombre+'.csv')).open('w', newline='', encoding='utf-8') as out:
        wr = csv.writer(out)
        wr.writerow(encabezado.split(','))
        wr.writerows(filas)


def relativo(a, b):
    """Error máximo / máximo de referencia en amplitud compleja, sin unidades."""
    return float(np.max(abs(a-b))/np.max(abs(b)))


