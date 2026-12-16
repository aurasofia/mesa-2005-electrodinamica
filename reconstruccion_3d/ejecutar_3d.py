"""Ampliación independiente de Mesa 2005. Ejecutar python3 ejecutar_3d.py."""
import argparse
import json
import sys
from pathlib import Path
import numpy as np
from reconstruir import BASE,calcular_campos,guardar_xyz
from fidelidad import tablas, verificar, graficar_errores, csv_datos
from resolucion import analizar
from localizacion import localizacion
from convergencia import estudiar
from espectro_util import diagnostico
from cortes import graficar
from volumen import html,laminas
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from inductancias import delgada
from parametros import W,Z0


def cresta(d,destino):
    """Radio de la cresta reactiva adaptada en cada altura. M en H y ρ en mm.

    La ecuación de adaptación sólo identifica la superficie dentro del barrido
    ya resuelto. No se altera S21. La última columna audita el valor muestreado.
    """
    umbral=np.hypot(delgada(),Z0/W)
    filas=[]
    for j,z in enumerate(d['z']):
        v=abs(d['Mi'][j].real)-umbral
        cruces=np.flatnonzero(v[1:]*v[:-1]<0)
        if not len(cruces):continue
        interp=CubicSpline(d['r'],v)
        for k in cruces:
            r=brentq(interp,d['r'][k],d['r'][k+1])
            filas.append(dict(zeta_mm=z,z_mm=z+8,rho_mm=r,umbral_nH=umbral*1e9,
                              muestra_abs_S21=max(abs(d['Sr'][j,k:k+2]))))
    csv_datos(destino/'cresta_reactiva.csv',filas)
    return dict(umbral_nH=umbral*1e9,radio_borde_mm=filas[0]['rho_mm'],
                radio_6p8_mm=min(filas,key=lambda f: abs(f['z_mm']-6.8))['rho_mm'])


def ejecutar(rapido=False,destino=None,sin_laminas=False):
    """Calcula campos, perfiles, anchos, controles, figuras y visor. Devuelve las métricas."""
    base=Path(destino).resolve() if destino else BASE/('rapido' if rapido else '')
    salida,figuras=base/'datos',base/'figuras'
    for path in (salida,figuras):
        path.mkdir(parents=True,exist_ok=True)
    print('1/5 · Corriente, placa y puertos',flush=True)
    d,a=calcular_campos(rapido)
    print('2/5 · Fasores y cubos de módulos',flush=True)
    np.savez_compressed(salida/'campos.npz',**d)
    guardar_xyz(d,salida,rapido)
    errores,dep=tablas(d,salida)
    res={'rapido':rapido,'anchos':analizar(d,salida),'errores':errores,
         'controles':verificar(d,a,salida),'cresta':cresta(d,salida)}
    print('3/5 · Mallas, cuadratura, banda espectral y referencia',flush=True)
    res['convergencia']=estudiar(salida,rapido)
    res['espectro']=diagnostico(a,salida)
    (salida/'resumen.json').write_text(json.dumps(res,ensure_ascii=False,indent=2,
                                      allow_nan=False,default=float),encoding='utf-8')
    print('4/5 · Cortes, perfiles, errores y escaneo',flush=True)
    graficar(d,figuras)
    localizacion(d,res,salida,figuras)
    graficar_errores(d,dep,figuras)
    print('5/5 · Visor local y láminas volumétricas',flush=True)
    html(d,base)
    if not sin_laminas:
        laminas(d,figuras,rapido)
    for k in ('reactivo','dinamico'):
        print(k,res['convergencia'][k+'_pico_z_mm'],'mm')
    print('Salida',base)
    return res


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rapido',action='store_true',help='Reducir el tamaño de la simulación y guardar en rapido/')
    parser.add_argument('--destino',type=Path,help='Usar otra carpeta de salida')
    parser.add_argument('--sin-laminas',action='store_true',help='Omitir los cuatro renderizados con Node, se conserva el visor')
    args=parser.parse_args()
    ejecutar(args.rapido,args.destino,args.sin_laminas)
