#!/usr/bin/env python3
"""Rellena las secciones «Narración enriquecida», AÑADIDOS y DUDAS de una ficha desde tres ficheros (T-100).

Lo usa generacion-pasaje: monta el borrador en una copia de la ficha (--salida), le pasa
tools/revisar_texto.py y, cuando el autor lo aprueba, lo aplica tal cual a la ficha real.

Uso:
  python3 tools/rellenar_ficha.py <ficha.md> <carpeta> --salida <copia.md>     # borrador, la ficha no cambia
  python3 tools/rellenar_ficha.py <ficha.md> <carpeta> --estado enriquecida    # aplica a la ficha y cambia «estado:»

En <carpeta> tienen que estar <nombre>.txt (narración enriquecida), <nombre>.add (AÑADIDOS) y <nombre>.dud
(DUDAS), donde <nombre> es el de la ficha sin «.md». Cada sección conserva su comentario <!-- … --> y se
sustituye su contenido entero: las DUDAS que ya tenga la ficha (resueltas o no) hay que copiarlas al .dud.
Sin --salida, escribe sobre la propia ficha. Código de salida 1 si falta un fichero, una sección o su comentario.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comprobar_ficha import ESTADOS  # noqa: E402

SECCIONES = [('Narración enriquecida', 'txt'), ('AÑADIDOS', 'add'), ('DUDAS', 'dud')]


class ErrorFicha(Exception):
    pass


def sustituir_seccion(texto, titulo, cuerpo):
    """Cambia el contenido de «## <titulo>» (tras su comentario) hasta el siguiente «## » o el final."""
    patron = re.compile(r'(^## ' + re.escape(titulo) + r'\n<!--.*?-->\n)(.*?)(?=^## |\Z)', re.S | re.M)
    encontrados = list(patron.finditer(texto))
    if len(encontrados) != 1:
        raise ErrorFicha(f'la sección «## {titulo}» con su comentario <!-- --> aparece {len(encontrados)} veces (debe ser 1)')
    m = encontrados[0]
    resto = texto[m.end(2):]
    final = '\n\n' if resto else '\n'
    return texto[:m.start(2)] + cuerpo.strip('\n') + final + resto


def cambiar_estado(texto, estado):
    if estado not in ESTADOS:
        raise ErrorFicha(f'estado «{estado}» desconocido (válidos: {", ".join(ESTADOS)})')
    nuevo, n = re.subn(r'^estado: *\S*$', 'estado: ' + estado, texto, count=1, flags=re.M)
    if n != 1:
        raise ErrorFicha('la ficha no tiene línea «estado:» en el frontmatter')
    return nuevo


def rellenar(texto, carpeta, nombre, estado=None):
    for titulo, ext in SECCIONES:
        ruta = os.path.join(carpeta, f'{nombre}.{ext}')
        if not os.path.isfile(ruta):
            raise ErrorFicha(f'falta {ruta}')
        with open(ruta, encoding='utf-8') as f:
            texto = sustituir_seccion(texto, titulo, f.read())
    if estado:
        texto = cambiar_estado(texto, estado)
    return texto


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('ficha')
    ap.add_argument('carpeta')
    ap.add_argument('--salida', help='escribir aquí en vez de sobre la ficha')
    ap.add_argument('--estado', help='nuevo valor de «estado:» (p. ej., enriquecida)')
    a = ap.parse_args(argv)
    nombre = os.path.basename(a.ficha)
    if nombre.endswith('.md'):
        nombre = nombre[:-3]
    try:
        with open(a.ficha, encoding='utf-8') as f:
            texto = rellenar(f.read(), a.carpeta, nombre, a.estado)
    except (ErrorFicha, OSError) as e:
        print(f'ERROR {a.ficha}: {e}', file=sys.stderr)
        return 1
    destino = a.salida or a.ficha
    with open(destino, 'w', encoding='utf-8') as f:
        f.write(texto)
    print(f'OK    {destino}' + (f'  [estado: {a.estado}]' if a.estado else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
