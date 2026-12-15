#!/usr/bin/env python3
"""Qué ha cambiado en el dorado de un capítulo tras regrabarlo (T-139, T-143).

`test_recorridos.py N --actualizar` reescribe `tests/dorado/capitulo-N.json`, y su diff de git es ilegible: cada
pantalla va con un id que es el hash de su texto, así que una pantalla que cambia aparece como borrada y otra nueva.
Este script empareja cada pantalla nueva con la vieja que tiene los mismos enlaces y las mismas variables, y enseña
solo las líneas de texto que cambian (una vez por cada cambio distinto). Sirve para comprobar, antes del commit, que
el dorado nuevo solo cambia lo que se quería cambiar.

Uso:
  python3 tools/comparar_dorado.py N                   # dorado actual frente al de HEAD
  python3 tools/comparar_dorado.py N --contra <rev>    # frente al de otra revisión de git
  python3 tools/comparar_dorado.py viejo.json nuevo.json
"""
import difflib
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cargar(args):
    if len(args) == 2 and all(a.endswith('.json') for a in args):
        return [json.load(open(a, encoding='utf-8')) for a in args]
    n = args[0]
    rev = args[args.index('--contra') + 1] if '--contra' in args else 'HEAD'
    ruta = f'tests/dorado/capitulo-{n}.json'
    viejo = subprocess.run(['git', 'show', f'{rev}:{ruta}'], cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(viejo.stdout), json.load(open(os.path.join(ROOT, ruta), encoding='utf-8'))


def main(args):
    if not args:
        print(__doc__)
        return 2
    a, b = cargar(args)
    pa, pb = a['pasos'], b['pasos']
    viejas = [k for k in pa if k not in pb]
    nuevas = [k for k in pb if k not in pa]
    print(f'Pantallas que cambian: {len(viejas)} viejas → {len(nuevas)} nuevas')
    if a.get('inicio') != b.get('inicio') or len(a.get('aristas', [])) != len(b.get('aristas', [])):
        print('AVISO: cambian el inicio o el número de aristas del recorrido')
    vistos, sin_pareja = set(), 0
    for k in nuevas:
        n = pb[k]
        pareja = [o for o in viejas if pa[o]['enlaces'] == n['enlaces'] and pa[o]['vars'] == n['vars']]
        if not pareja:
            sin_pareja += 1
            continue
        o = pa[pareja[0]]
        cambio = tuple(l for l in difflib.unified_diff(o['texto'].split('\n'), n['texto'].split('\n'), lineterm='', n=0)
                       if l[:1] in '+-' and l[:3] not in ('+++', '---'))
        if cambio and cambio not in vistos:
            vistos.add(cambio)
            print(f'\n--- enlaces: {n["enlaces"]}')
            print('\n'.join(l[:140] for l in cambio))
    if sin_pareja:
        print(f'\n{sin_pareja} pantalla(s) nueva(s) sin otra vieja con los mismos enlaces y variables: cambia el estado '
              'o las opciones, no solo el texto; mira el diff completo.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
