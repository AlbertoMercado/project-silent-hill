#!/usr/bin/env python3
"""Demuestra que mover ficheros de texto NO ha cambiado su contenido.

Uso:
  python3 tools/comprobar_contenido.py guardar  <carpeta|fichero>... -o instantanea.json
  python3 tools/comprobar_contenido.py comparar instantanea.json <carpeta|fichero>...

`guardar` registra, por cada fichero, un hash de su texto normalizado
(saltos de línea LF, sin espacios al final de línea, sin líneas vacías sobrantes
al final) y su nombre. `comparar` comprueba que en las rutas nuevas está exactamente
el mismo conjunto de (nombre, hash): ninguno falta, ninguno sobra, ninguno cambió.
Se puede mover un fichero de carpeta, pero no renombrarlo ni editarlo.
Código de salida 0 = idéntico; 1 = diferencias.
"""
import argparse
import hashlib
import json
import os
import sys


def normalizar(texto):
    lineas = [l.rstrip() for l in texto.replace('\r\n', '\n').replace('\r', '\n').split('\n')]
    return '\n'.join(lineas).rstrip('\n') + '\n'


def ficheros(rutas):
    for r in rutas:
        if os.path.isfile(r):
            yield r
        else:
            for raiz, _, nombres in os.walk(r):
                for n in sorted(nombres):
                    yield os.path.join(raiz, n)


def huellas(rutas):
    out = []
    for f in ficheros(rutas):
        with open(f, encoding='utf-8') as fh:
            h = hashlib.sha256(normalizar(fh.read()).encode('utf-8')).hexdigest()
        out.append([os.path.basename(f), h])
    return sorted(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='orden', required=True)
    g = sub.add_parser('guardar')
    g.add_argument('rutas', nargs='+')
    g.add_argument('-o', '--salida', required=True)
    c = sub.add_parser('comparar')
    c.add_argument('instantanea')
    c.add_argument('rutas', nargs='+')
    a = ap.parse_args()

    if a.orden == 'guardar':
        datos = huellas(a.rutas)
        with open(a.salida, 'w', encoding='utf-8') as fh:
            json.dump(datos, fh, indent=1, ensure_ascii=False)
        print(f'{len(datos)} ficheros registrados en {a.salida}')
        return 0

    with open(a.instantanea, encoding='utf-8') as fh:
        antes = [tuple(x) for x in json.load(fh)]
    despues = [tuple(x) for x in huellas(a.rutas)]
    faltan = [x for x in antes if x not in despues]
    sobran = [x for x in despues if x not in antes]
    if not faltan and not sobran:
        print(f'OK: {len(antes)} ficheros con contenido idéntico')
        return 0
    for n, _ in faltan:
        print(f'FALTA o CAMBIÓ: {n}')
    for n, _ in sobran:
        print(f'SOBRA o CAMBIÓ: {n}')
    return 1


if __name__ == '__main__':
    sys.exit(main())
