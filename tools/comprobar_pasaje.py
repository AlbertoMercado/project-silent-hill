#!/usr/bin/env python3
"""Comprueba que el pasaje implementado en `fuente/` coincide con la «Narración enriquecida» de su ficha.

Uso:
  python3 tools/comprobar_pasaje.py diseno                       # todas las fichas implementadas/verificadas
  python3 tools/comprobar_pasaje.py diseno/cap3/fichas/hall.md   # una ficha

Solo se comprueban las fichas en estado `implementada` o `verificada` (las demás se saltan).
Cada una debe tener `pasaje: <nombre exacto del pasaje>`; el pasaje se busca en `Capitulo N/fuente/`, o en
`shared/verdad/` si la ficha es de un fragmento de la Verdad (`capitulo: verdad`, `diseno/verdad/`, docs/VERDAD.md), o en
`shared/comun/` si es texto común (`capitulo: comun`, `diseno/comun/`, docs/JUEGO.md), o en `shared/aviso/` si es el
aviso de contenido (`capitulo: aviso`, ficha en `diseno/comun/`).
Se comparan el texto y el markup completos, línea a línea. No cuentan: los comentarios `<!-- ... -->`
(cabecera «lee/escribe», marca final), los espacios al final de línea ni las líneas vacías del
principio y del final. Sí cuentan las palabras, las líneas vacías interiores y los saltos de párrafo.
Código de salida 0 = coinciden; 1 = diferencias.
"""
import argparse
import difflib
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_ficha as cf  # noqa: E402
import lint_twee as lt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTADOS_IMPLEMENTADOS = ('implementada', 'verificada')


def normalizar(texto):
    texto = re.sub(r'<!--.*?-->', '', texto, flags=re.S)
    lineas = [l.rstrip() for l in texto.replace('\r\n', '\n').split('\n')]
    return '\n'.join(lineas).strip('\n')


def comparar(ficha_texto, pasajes):
    """Lista de errores de una ficha frente a los pasajes ({nombre: {'text': ...}}); [] si coincide o no aplica."""
    meta, cuerpo = cf.partir(ficha_texto)
    if meta is None:
        return ['la ficha no tiene cabecera']
    if meta.get('estado') not in ESTADOS_IMPLEMENTADOS:
        return []
    nombre = meta.get('pasaje', '')
    if not nombre:
        return ['falta `pasaje: <nombre en fuente/>` en la cabecera']
    if nombre not in pasajes:
        return [f'el pasaje «{nombre}» no existe en fuente/']
    enriquecida = cf.secciones(cuerpo).get('narracion enriquecida', '')
    # secciones() ya quita comentarios y recorta; se vuelve a leer en bruto para conservar las líneas vacías
    m = re.search(r'^## Narraci[oó]n enriquecida\s*$(.*?)(?=^## |\Z)', cuerpo, re.S | re.M)
    esperado = normalizar(m.group(1)) if m else ''
    if not enriquecida.strip():
        return ['la ficha no tiene «Narración enriquecida»']
    real = normalizar(pasajes[nombre]['text'])
    if real == esperado:
        return []
    diff = list(difflib.unified_diff(esperado.split('\n'), real.split('\n'),
                                     'ficha (Narración enriquecida)', f'fuente ({nombre})', lineterm='', n=0))
    return ['el pasaje no coincide con la ficha:'] + [('      ' + l)[:150] for l in diff[:14]] + \
           (['      …'] if len(diff) > 14 else [])


def carpeta_de(capitulo, raiz=ROOT):
    """Dónde vive el pasaje de una ficha: `Capitulo N/fuente/` o, para `capitulo: verdad`, `shared/verdad/`."""
    if capitulo in ('verdad', 'comun', 'aviso'):
        return os.path.join(raiz, 'shared', capitulo)
    return os.path.join(raiz, f'Capitulo {capitulo}', 'fuente') if capitulo.isdigit() else None


def pasajes_del_capitulo(n, raiz=ROOT):
    carpeta = carpeta_de(str(n), raiz)
    if carpeta is None:
        return None
    if not os.path.isdir(carpeta):
        return None
    return lt.collect([carpeta])[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('rutas', nargs='+')
    a = ap.parse_args()
    fichas = cf.recoger(a.rutas, False)
    total, comprobadas, cache = 0, 0, {}
    for f in fichas:
        with open(f, encoding='utf-8') as fh:
            texto = fh.read()
        meta, _ = cf.partir(texto)
        if not meta or meta.get('estado') not in ESTADOS_IMPLEMENTADOS:
            continue
        comprobadas += 1
        cap = meta.get('capitulo', '')
        if cap not in cache:
            cache[cap] = pasajes_del_capitulo(cap)
        sitio = f'shared/{cap}/' if cap in ('verdad', 'comun', 'aviso') else 'Capitulo %s/fuente/' % cap
        errores = ['no se encuentra ' + sitio] if cache[cap] is None else comparar(texto, cache[cap])
        if errores:
            total += 1
            print(f'ERROR {f}')
            for e in errores:
                print(f'   - {e}' if not e.startswith('      ') else e)
        else:
            print(f'OK    {f}  [{meta["estado"]}] = «{meta["pasaje"]}»')
    print(f'{comprobadas} ficha(s) implementada(s) comprobada(s), {total} con diferencias.')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
