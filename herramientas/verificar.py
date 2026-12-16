"""Verifica las dos entregas y, opcionalmente, sus datos regenerados.

No requiere paquetes externos. El cotejo de una corrida es estricto a nivel
de bytes, no una prueba de equivalencia física entre distintas plataformas.
"""
import argparse
import hashlib
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ETAPAS = {"reproduccion": "resultados", "reconstruccion_3d": "datos"}
NUMEROS = {".npz", ".csv", ".json"}


def resumen(archivo):
    """Calcula SHA-256 en bloques sin cargar los volúmenes en memoria."""
    h = hashlib.sha256()
    with archivo.open("rb") as f:
        for bloque in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloque)
    return h.hexdigest()


def comprobar(ruta, esperado, errores):
    if not ruta.is_file():
        errores.append(f"Falta {ruta}")
    elif resumen(ruta) != esperado:
        with ruta.open("rb") as f:
            puntero = f.read(80).startswith(b"version https://git-lfs.github.com/spec/")
        aviso = "Falta el contenido de Git LFS. Ejecuta git lfs pull" if puntero else "SHA-256 diferente"
        errores.append(f"{aviso} en {ruta}")
    else:
        return 1
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corrida", type=Path, help="Directorio que contiene ambas etapas completas")
    args = parser.parse_args()
    errores = []
    total = repetidos = 0
    for etapa, datos in ETAPAS.items():
        base = RAIZ / etapa
        lineas = (base / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
        for fila in lineas:
            esperado, nombre = fila.split("  ", 1)
            total += comprobar(base / nombre, esperado, errores)
            if args.corrida and Path(nombre).parent == Path(datos) and Path(nombre).suffix in NUMEROS:
                repetidos += comprobar(args.corrida / etapa / nombre, esperado, errores)
    nucleo = RAIZ / "reconstruccion_3d" / "nucleo"
    pares = 0
    for modulo in sorted(nucleo.glob("*.py")):
        pares += comprobar(RAIZ / "reproduccion" / modulo.name, resumen(modulo), errores)
    if pares != 9:
        errores.append("Se esperaban nueve módulos comunes idénticos.")
    print(f"Archivos de referencia verificados: {total}. Módulos comunes idénticos: {pares}.")
    if args.corrida:
        print(f"Archivos de datos regenerados idénticos: {repetidos}.")
    for mensaje in errores:
        print(mensaje, file=sys.stderr)
    if errores:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
