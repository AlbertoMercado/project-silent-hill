#!/usr/bin/env python3
"""Qué ha cambiado en el dorado de un capítulo tras regrabarlo (T-139, T-143, T-203).

`test_recorridos.py N --actualizar` reescribe `tests/dorado/capitulo-N.json`, y su diff de git es ilegible: cada
pantalla va con un id que es el hash de su texto, así que una pantalla que cambia aparece como borrada y otra nueva.
Este script empareja cada pantalla nueva con la vieja que más se le parece (texto, variables y enlaces) y enseña, campo
a campo, qué cambia y en cuántas pantallas: las líneas de texto, el valor de cada variable y las opciones. Sirve para
comprobar, antes del commit, que el dorado nuevo solo cambia lo que se quería cambiar.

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
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANCHO = 140    # caracteres que se enseñan de cada línea o valor


def cargar(args):
    if len(args) == 2 and all(a.endswith('.json') for a in args):
        return [json.load(open(a, encoding='utf-8')) for a in args]
    n = args[0]
    rev = args[args.index('--contra') + 1] if '--contra' in args else 'HEAD'
    ruta = f'tests/dorado/capitulo-{n}.json'
    viejo = subprocess.run(['git', 'show', f'{rev}:{ruta}'], cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(viejo.stdout), json.load(open(os.path.join(ROOT, ruta), encoding='utf-8'))


def lineas_distintas(viejo, nuevo):
    """Líneas de texto que cambian, con su signo («-» vieja, «+» nueva)."""
    return tuple(l for l in difflib.unified_diff(viejo.split('\n'), nuevo.split('\n'), lineterm='', n=0)
                 if l[:1] in '+-' and l[:3] not in ('+++', '---'))


def variables_distintas(vieja, nueva):
    """[(variable, valor viejo, valor nuevo)] de las que cambian; None = no estaba."""
    v, n = vieja['vars'], nueva['vars']
    return [(c, v.get(c), n.get(c)) for c in sorted(set(v) | set(n)) if v.get(c) != n.get(c)]


def emparejar(viejas, nuevas):
    """Empareja cada pantalla nueva con la vieja que más se le parece, sin repetir ninguna: {nueva: vieja}.

    Se parecen más cuantos menos campos cambian: variables, líneas de texto y enlaces. `viejas` y `nuevas` son
    {id: pantalla}. Si hay más nuevas que viejas, las que sobran se quedan sin pareja.
    """
    def huella(p):
        return ({(c, str(x)) for c, x in p['vars'].items()}, set(p['texto'].split('\n')), set(p['enlaces']))

    hv, hn = {k: huella(p) for k, p in viejas.items()}, {k: huella(p) for k, p in nuevas.items()}
    distancias = sorted((sum(len(a ^ b) for a, b in zip(hv[v], hn[n])), i, j, n, v)
                        for i, n in enumerate(hn) for j, v in enumerate(hv))
    parejas, usadas = {}, set()
    for _, _, _, n, v in distancias:
        if n not in parejas and v not in usadas:
            parejas[n] = v
            usadas.add(v)
    return parejas


def contar_cambios(viejas, nuevas, parejas):
    """Tres contadores con cuántas pantallas tienen cada cambio: de texto, de variables y de enlaces."""
    texto, variables, enlaces = Counter(), Counter(), Counter()
    for n, v in parejas.items():
        a, b = viejas[v], nuevas[n]
        lineas = lineas_distintas(a['texto'], b['texto'])
        if lineas:
            texto[lineas] += 1
        for c, x, y in variables_distintas(a, b):
            variables[(c, str(x), str(y))] += 1
        if a['enlaces'] != b['enlaces']:
            enlaces[(tuple(a['enlaces']), tuple(b['enlaces']))] += 1
    return texto, variables, enlaces


def main(args):
    if not args:
        print(__doc__)
        return 2
    a, b = cargar(args)
    # La pantalla inicial de un capítulo va en «pantallas»; las de los paseos, en «pasos»
    pa, pb = ({**x.get('pantallas', {}), **x['pasos']} for x in (a, b))
    viejas = {k: p for k, p in pa.items() if k not in pb}
    nuevas = {k: p for k, p in pb.items() if k not in pa}
    print(f'Pantallas que cambian: {len(viejas)} viejas → {len(nuevas)} nuevas (de {len(pb)})')
    if a.get('inicio') != b.get('inicio') or len(a.get('aristas', [])) != len(b.get('aristas', [])):
        print('AVISO: cambian el inicio o el número de aristas del recorrido')
    parejas = emparejar(viejas, nuevas)
    texto, variables, enlaces = contar_cambios(viejas, nuevas, parejas)
    if texto:
        print('\n== Texto (cuántas pantallas tienen cada cambio)')
        for lineas, veces in texto.most_common():
            print(f'\n×{veces}')
            print('\n'.join(l[:ANCHO] for l in lineas))
    if variables:
        print('\n== Variables')
        for (c, x, y), veces in variables.most_common():
            print(f'×{veces}  {c}: {x[:ANCHO]} → {y[:ANCHO]}')
    if enlaces:
        print('\n== Enlaces')
        for (x, y), veces in enlaces.most_common():
            print(f'×{veces}  {list(x)} → {list(y)}')
    sobran_n, sobran_v = len(nuevas) - len(parejas), len(viejas) - len(parejas)
    if sobran_n or sobran_v:
        print(f'\nSin pareja: {sobran_n} nueva(s) y {sobran_v} vieja(s): el recorrido tiene más o menos pantallas que antes.')
        for signo, sueltas in (('+', [p for k, p in nuevas.items() if k not in parejas]),
                               ('-', [p for k, p in viejas.items() if k not in parejas.values()])):
            for p in sueltas:
                print(f'{signo} {" ".join(p["texto"].split())[:ANCHO]}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
