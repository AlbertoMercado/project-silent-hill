#!/usr/bin/env python3
"""Utilidades de imagen para el rol `arte` (guía de arte, `diseno/arte/README.md`; skill `.claude/skills/arte/`).

Las imágenes llegan de Gemini a la conversación (a menudo en WebP). Sirve para revisarlas a fondo antes de aprobarlas
(ver una zona ampliada: una ventana, una mano, el pelo) y para guardar la aprobada en `Concept Art/` sin pisar nada.

Uso:
  python3 tools/imagen_arte.py info <imagen>
      tamaño, modo y formato.
  python3 tools/imagen_arte.py cuadricula <imagen> <salida.png> [--paso 100]
      copia con una cuadrícula numerada en píxeles, para saber qué coordenadas recortar.
  python3 tools/imagen_arte.py recortar <imagen> <x0> <y0> <x1> <y1> <salida.png> [--zoom 3]
      recorta la caja (en píxeles de la imagen original) y la amplía para revisarla.
  python3 tools/imagen_arte.py guardar <origen> "Concept Art/<carpeta>/<nombre> vX.Y.png"
      convierte a PNG (RGB) y la guarda en `Concept Art/`. Nunca sobrescribe: si ya existe, falla y hay que subir
      la versión. Crea la carpeta si no existe.

Las copias de revisión (cuadrícula y recortes) van al directorio temporal de la sesión, nunca al repo.
Código de salida 0 = hecho; 1 = error (fichero que no existe, destino ya ocupado o fuera de `Concept Art/`).
"""
import argparse
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
CONCEPT = ROOT / 'Concept Art'


def abrir(ruta):
    p = Path(ruta)
    if not p.is_file():
        sys.exit(f'No existe: {ruta}')
    return Image.open(p)


def info(a):
    im = abrir(a.imagen)
    print(f'{a.imagen}: {im.size[0]}×{im.size[1]}, modo {im.mode}, formato {im.format}')


def cuadricula(a):
    im = abrir(a.imagen).convert('RGB')
    d = ImageDraw.Draw(im)
    fuente = ImageFont.load_default()
    ancho, alto = im.size
    for x in range(0, ancho, a.paso):
        d.line([(x, 0), (x, alto)], fill=(255, 0, 0), width=1)
        d.text((x + 2, 2), str(x), fill=(255, 255, 0), font=fuente)
    for y in range(0, alto, a.paso):
        d.line([(0, y), (ancho, y)], fill=(255, 0, 0), width=1)
        d.text((2, y + 2), str(y), fill=(255, 255, 0), font=fuente)
    im.save(a.salida)
    print(f'Cuadrícula cada {a.paso} px: {a.salida}')


def recortar(a):
    im = abrir(a.imagen)
    ancho, alto = im.size
    x0, y0, x1, y1 = max(0, a.x0), max(0, a.y0), min(ancho, a.x1), min(alto, a.y1)
    if x1 <= x0 or y1 <= y0:
        sys.exit(f'Caja vacía o fuera de la imagen ({ancho}×{alto})')
    zona = im.crop((x0, y0, x1, y1)).convert('RGB')
    zona = zona.resize(((x1 - x0) * a.zoom, (y1 - y0) * a.zoom), Image.LANCZOS)
    zona.save(a.salida)
    print(f'Recorte {x0},{y0}–{x1},{y1} ×{a.zoom}: {a.salida}')


def guardar(a):
    im = abrir(a.origen)
    destino = Path(a.destino)
    destino_abs = (ROOT / destino) if not destino.is_absolute() else destino
    try:
        destino_abs.resolve().relative_to(CONCEPT.resolve())
    except ValueError:
        sys.exit(f'El destino tiene que estar dentro de `Concept Art/`: {a.destino}')
    if destino_abs.suffix.lower() != '.png':
        sys.exit('El destino tiene que ser .png')
    if destino_abs.exists():
        sys.exit(f'Ya existe: {a.destino}. No se sobrescribe: sube la versión (v1.1, v2.0…).')
    destino_abs.parent.mkdir(parents=True, exist_ok=True)
    im.convert('RGB').save(destino_abs)
    print(f'Guardada: {destino_abs.relative_to(ROOT)} ({im.size[0]}×{im.size[1]}, original {im.format})')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='orden', required=True)
    s = sub.add_parser('info')
    s.add_argument('imagen')
    s.set_defaults(f=info)
    s = sub.add_parser('cuadricula')
    s.add_argument('imagen')
    s.add_argument('salida')
    s.add_argument('--paso', type=int, default=100)
    s.set_defaults(f=cuadricula)
    s = sub.add_parser('recortar')
    s.add_argument('imagen')
    for c in ('x0', 'y0', 'x1', 'y1'):
        s.add_argument(c, type=int)
    s.add_argument('salida')
    s.add_argument('--zoom', type=int, default=3)
    s.set_defaults(f=recortar)
    s = sub.add_parser('guardar')
    s.add_argument('origen')
    s.add_argument('destino')
    s.set_defaults(f=guardar)
    a = ap.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
