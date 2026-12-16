"""Punto de entrada. Ejecutar desde cualquier carpeta con Python 3.9+."""
import argparse
import json
from pathlib import Path
import numpy as np
from figuras45 import ejecutar, plt, ESTILO
from espectro_angular import calcular
from simulaciones import barridos
from validacion import estudio
import graficas


def main(rapido=False, destino=None):
    """Ejecuta los experimentos y comprobaciones. Devuelve métricas en SI o unidades indicadas.

    rapido reduce mallas, nunca sustituye FEM. destino es directorio opcional.
    Las figuras y tablas se regeneran, la guía documenta el caso completo.
    """
    base = Path(__file__).resolve().parent
    root = Path(destino) if destino else (base/'rapido' if rapido else base)
    f, d = root/'figuras', root/'resultados'
    print('1/4 · Puertos y búsqueda del máximo',flush=True)
    red = ejecutar(root, rapido)
    print('2/4 · Espectro FEM y flujo complejo',flush=True)
    n, orden = (1024,6) if rapido else (4096,12)
    a = calcular(n, orden)
    extra = calcular(2*n, orden, 60)
    obs, datos = barridos(a,extra,d,rapido)
    print('3/4 · Vacío, FDFD, referencia, convergencia y balances',flush=True)
    pruebas, series = estudio(a,extra,n,orden,d,rapido)
    informe = dict(rapido=rapido,red=red,simulacion=obs,validacion=pruebas)
    (d/'metricas.json').write_text(json.dumps(informe,indent=2,allow_nan=False,
                                  default=float),encoding='utf-8')
    if (obs['min_eig_dinamico'] < -1e-6 or obs['balance_R']>1e-10 or
            pruebas['err_M']>1e-3 or pruebas['absorcion_min']<-1e-6 or
            pruebas['err_disco']>1e-8 or red['error_ec5']>1e-10):
        raise ArithmeticError("Revisar resultados/metricas.json. Algún control falló.")
    print('4/4 · Gráficas vectoriales y PNG',flush=True)
    with plt.rc_context(ESTILO):
        graficas.resultados(f,datos,obs)
        graficas.controles(f,a,series)
    print('R (Ω)   z/d       dB       borde   [modelo reactivo]')
    for R,mod,z,mm,db,borde,i in obs['picos'][::3]:
        print(f'{R:5d}  {z:.6f}  {db:7.3f}   {bool(borde)}')
    print('Salida en', root)
    return informe


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rapido',action='store_true',help='Guarda una prueba en rapido/')
    parser.add_argument('--destino',type=Path,help='Directorio alternativo de resultados')
    args=parser.parse_args()
    main(args.rapido,args.destino)
