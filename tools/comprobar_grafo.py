#!/usr/bin/env python3
"""Compara el diseño de un capítulo (diseno/capN/diseno.md) con los enlaces reales de su código.

Uso:
  python3 tools/comprobar_grafo.py N                         # comprueba diseno/capN/diseno.md contra "Capitulo N/fuente"
  python3 tools/comprobar_grafo.py N --generar -o ruta.md    # borrador de diseno.md sacado del código (no pisa un fichero existente salvo --forzar)
  python3 tools/comprobar_grafo.py N --parcial               # capítulo a medio migrar: no cuenta lo que aún falta (T-005)

Qué se compara (la condición de cada transición es texto libre y no se comprueba):
  - los pasajes navegables de `fuente/` (sin StoryTitle, StoryData ni pasajes `startup`) contra la tabla «Pasajes»
  - las transiciones de `fuente/` contra la tabla «Transiciones» (de | a | condición)
  - la tabla «Transiciones» contra el grafo Mermaid, si lo hay (que el dibujo no mienta)
Se reconocen [[enlaces]] y (goto:/display:/link-goto:/go-to:/include:); un enlace dinámico
con prefijo, p. ej. (goto: "Página " + ...), se expande a los pasajes que empiezan por él.
También (T-059, los mismos que el lint): (set:_destino to "X") cuenta como enlace a X, y un pasaje que muestra una tabla
con la etiqueta «datos» enlaza con cada valor de su clave "pasaje" (el menú del hall del cap. 3).
Código de salida 0 = coinciden; 1 = diferencias.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lint_twee as lt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESPECIALES = {'StoryTitle', 'StoryData'}


def carpeta_fuente(n):
    return os.path.join(ROOT, f'Capitulo {n}', 'fuente')


def ruta_diseno(n):
    return os.path.join(ROOT, 'diseno', f'cap{n}', 'diseno.md')


def extraer(carpeta):
    """(titulo, {pasaje: etiquetas}, {(de, a)}) a partir del código."""
    pasajes, _, _ = lt.collect([carpeta])
    titulo = pasajes.get('StoryTitle', {}).get('text', '').strip()
    nav = {n: p['tags'] for n, p in pasajes.items()
           if n not in ESPECIALES and not {'startup', 'stylesheet', 'script'} & set(p['tags'])}
    aristas = set()
    for nombre, p in pasajes.items():
        if nombre not in nav:
            continue
        for destino in lt.all_targets(p['text'], pasajes):
            aristas.add((nombre, destino))
        for prefijo in lt.dyn_prefixes(p['text']):
            for destino in nav:
                if destino.startswith(prefijo):
                    aristas.add((nombre, destino))
    return titulo, nav, aristas


# ---------------------------------------------------------------- generar
def escapar(s):
    return s.replace('"', '#quot;')


def desescapar(s):
    return s.replace('#quot;', '"')


def generar(n, titulo, nav, aristas):
    orden = sorted(nav)
    ids = {nombre: f'p{i}' for i, nombre in enumerate(orden, 1)}
    destinos_externos = sorted({a for _, a in aristas if a not in ids})
    for a in destinos_externos:
        ids[a] = f'p{len(ids) + 1}'
    out = [f'# Diseño del capítulo {n}' + (f' — {titulo}' if titulo else ''), '',
           '> Borrador **generado desde el código** (`tools/comprobar_grafo.py --generar`). Las tablas «Pasajes» y',
           '> «Transiciones» y el grafo reflejan lo que hay en `fuente/`. Las demás secciones las completa el rol',
           '> Diseño de capítulos. La columna «condición» es texto libre y no se comprueba.', '',
           '## Objetivo del capítulo', '', '(por completar)', '',
           '## Información que debe aparecer', '', '(por completar)', '',
           '## Decisiones importantes', '', '(por completar)', '',
           '## Pasajes', '', '| pasaje | tipo | ficha |', '|---|---|---|']
    for nombre in orden:
        tipo = 'inicio' if 'escena-principal' in nav[nombre] else 'escena'
        out.append(f'| {nombre} | {tipo} | — |')
    out += ['', '## Grafo', '', '```mermaid', 'flowchart TD']
    for nombre, i in ids.items():
        out.append(f'  {i}["{escapar(nombre)}"]')
    for de, a in sorted(aristas):
        out.append(f'  {ids[de]} --> {ids[a]}')
    out += ['```', '', '## Transiciones', '', '| de | a | condición |', '|---|---|---|']
    for de, a in sorted(aristas):
        out.append(f'| {de} | {a} | — |')
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------- leer diseño
def tabla(texto, seccion):
    """Filas (listas de celdas) de la primera tabla bajo `## seccion`."""
    m = re.search(rf'^## {re.escape(seccion)}\s*$(.*?)(?=^## |\Z)', texto, re.S | re.M)
    if not m:
        return None
    filas = []
    for linea in m.group(1).splitlines():
        if linea.startswith('|') and not re.match(r'^\|[\s\-|:]+\|?\s*$', linea):
            celdas = [c.strip().strip('`') for c in linea.strip().strip('|').split('|')]
            filas.append(celdas)
    return filas[1:]  # sin la cabecera


def mermaid(texto):
    m = re.search(r'```mermaid\n(.*?)```', texto, re.S)
    if not m:
        return None
    cuerpo = m.group(1)
    nombres = {i: desescapar(l) for i, l in re.findall(r'(\w+)\["(.*?)"\]', cuerpo)}
    aristas = set()
    for a, b in re.findall(r'(\w+)\s*-->(?:\|[^|]*\|)?\s*(\w+)', cuerpo):
        aristas.add((nombres.get(a, a), nombres.get(b, b)))
    return aristas


def leer_diseno(texto):
    pasajes = tabla(texto, 'Pasajes')
    trans = tabla(texto, 'Transiciones')
    return ({f[0] for f in pasajes} if pasajes is not None else None,
            {(f[0], f[1]) for f in trans if len(f) >= 2} if trans is not None else None,
            mermaid(texto))


# ---------------------------------------------------------------- comparar
def comparar(texto_diseno, nav, aristas, parcial=False):
    """Lista de diferencias (vacía = coinciden). Con parcial (capítulo a medio migrar, T-005), no cuenta lo que falta:
    los pasajes del diseño que aún no están en el código ni los enlaces que salen de ellos."""
    pasajes, trans, grafo = leer_diseno(texto_diseno)
    errores = []
    if pasajes is None:
        errores.append('el diseño no tiene la tabla «Pasajes»')
    else:
        for p in sorted(set(nav) - pasajes):
            errores.append(f'pasaje en el código y no en el diseño: {p}')
        for p in sorted(pasajes - set(nav)) if not parcial else []:
            errores.append(f'pasaje en el diseño y no en el código: {p}')
    if trans is None:
        errores.append('el diseño no tiene la tabla «Transiciones»')
        return errores
    for de, a in sorted(aristas - trans):
        errores.append(f'enlace en el código y no en el diseño: {de} -> {a}')
    for de, a in sorted(trans - aristas):
        if parcial and de not in nav:
            continue
        errores.append(f'enlace en el diseño y no en el código: {de} -> {a}')
    if grafo is not None:
        for de, a in sorted(trans - grafo):
            errores.append(f'en la tabla pero no en el dibujo Mermaid: {de} -> {a}')
        for de, a in sorted(grafo - trans):
            errores.append(f'en el dibujo Mermaid pero no en la tabla: {de} -> {a}')
    return errores


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('capitulo', type=int)
    ap.add_argument('--generar', action='store_true')
    ap.add_argument('-o', '--salida', help='con --generar: fichero de salida (por defecto, escribe en pantalla)')
    ap.add_argument('--forzar', action='store_true')
    ap.add_argument('--parcial', action='store_true',
                    help='capítulo a medio migrar (T-005): no cuenta los pasajes del diseño que aún faltan ni sus enlaces')
    a = ap.parse_args()
    fuente = carpeta_fuente(a.capitulo)
    if not os.path.isdir(fuente):
        print(f'El capítulo {a.capitulo} no tiene carpeta fuente/ ({fuente}): nada que comparar.')
        return 1
    titulo, nav, aristas = extraer(fuente)
    if a.generar:
        texto = generar(a.capitulo, titulo, nav, aristas)
        if not a.salida:
            sys.stdout.write(texto)
            return 0
        if os.path.exists(a.salida) and not a.forzar:
            print(f'{a.salida} ya existe; usa --forzar para sobrescribirlo.')
            return 1
        os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
        with open(a.salida, 'w', encoding='utf-8') as fh:
            fh.write(texto)
        print(f'Generado {a.salida}: {len(nav)} pasajes, {len(aristas)} transiciones.')
        return 0
    ruta = ruta_diseno(a.capitulo)
    if not os.path.exists(ruta):
        print(f'No existe {os.path.relpath(ruta, ROOT)}.')
        return 1
    with open(ruta, encoding='utf-8') as fh:
        errores = comparar(fh.read(), nav, aristas, a.parcial)
    if errores:
        print(f'El diseño del capítulo {a.capitulo} no coincide con el código:')
        for e in errores:
            print(f'   - {e}')
        return 1
    extra = ' (parcial: solo lo ya migrado)' if a.parcial else ''
    print(f'OK: diseño del capítulo {a.capitulo} coincide con el código ({len(nav)} pasajes, {len(aristas)} transiciones){extra}.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
