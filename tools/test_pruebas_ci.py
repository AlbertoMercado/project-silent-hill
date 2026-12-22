#!/usr/bin/env python3
"""Pruebas de tools/pruebas_ci.py (qué pruebas repite la CI). Uso: python3 tools/test_pruebas_ci.py"""
import ast
import os
import stat
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pruebas_ci as pc  # noqa: E402

fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


idx = pc.indice()
caps = pc.capitulos(idx)
todas = ['codigo'] + [f'recorridos {n}' for n in caps]


def cambian(ruta):
    """Pruebas cuya huella cambia si cambia (o aparece) ese fichero."""
    otro = dict(idx, **{ruta: 'otro'})
    return {p for p in todas if pc.huella(p, idx) != pc.huella(p, otro)}


R = {n: f'recorridos {n}' for n in caps}
comprobar('biblia, fichas, pendientes, web y arte: ninguna prueba',
          not any(cambian(r) for r in ('bible/mundo.md', 'pendientes.md', 'diseno/cap4/diseno.md', 'web/series.json',
                                       'Concept Art/x.png', 'tools/pendientes.py')))
comprobar('un pasaje: solo su capítulo', all(cambian(f'Capitulo {n}/fuente/nuevo.twee') == {R[n]} for n in caps))
comprobar('un dorado o unas semillas: solo su capítulo',
          all(cambian(f'tests/{c}/capitulo-{n}.json') == {R[n]} for n in caps for c in ('dorado', 'semillas')))
comprobar('código común: todas', cambian('shared/logic/codigo.twee') == set(todas), cambian('shared/logic/codigo.twee'))
comprobar('shared/juego: codigo y desde el cap. 3', cambian('shared/juego/juego.twee') == {'codigo'} | {R[n] for n in caps if n >= 3})
comprobar('el workflow y el formato de Harlowe: todas',
          all(cambian(r) == set(todas) for r in ('.github/workflows/build.yml', 'tools/storyformats/harlowe-3.3.9/format.js')))
comprobar('un arnés de tests/: codigo', cambian('tests/verdad/arnes.twee') == {'codigo'})
comprobar('un capítulo nuevo: codigo', cambian('Capitulo 9/fuente/_historia.twee') == {'codigo'})

# La huella de un capítulo cubre todas las carpetas que compila tools/build.sh (con un tweego falso que las apunta)
with tempfile.TemporaryDirectory() as d:
    falso = os.path.join(d, 'tweego')
    with open(falso, 'w') as f:
        f.write('#!/bin/sh\nfor a in "$@"; do echo "$a"; done > "$APUNTAR"\n')
    os.chmod(falso, os.stat(falso).st_mode | stat.S_IEXEC)
    for n in caps:
        apunte = os.path.join(d, f'{n}.txt')
        subprocess.run(['tools/build.sh', str(n)], cwd=pc.RAIZ, check=True, capture_output=True,
                       env=dict(os.environ, PATH=d + os.pathsep + os.environ['PATH'], APUNTAR=apunte))
        args = open(apunte, encoding='utf-8').read().splitlines()
        entradas = {a.rstrip('/') + '/' for a in args[args.index('-o') + 2:]}
        comprobar(f'cap. {n}: entran las {len(entradas)} carpetas de build.sh', entradas and entradas <= set(pc.prefijos(R[n])),
                  entradas - set(pc.prefijos(R[n])))

# Los módulos del repo que importa cada test (también dentro de funciones) entran en su huella
for prueba, tests in [('codigo', [p for p in pc.CODIGO if p.startswith('tools/test_')])] + [(R[n], ['tools/test_recorridos.py']) for n in caps if n >= 3]:
    vistos, cola = set(), list(tests)
    while cola:
        r = cola.pop()
        if r in vistos:
            continue
        vistos.add(r)
        for nodo in ast.walk(ast.parse(open(os.path.join(pc.RAIZ, r), encoding='utf-8').read())):
            nombres = [a.name for a in nodo.names] if isinstance(nodo, ast.Import) else [nodo.module] if isinstance(nodo, ast.ImportFrom) else []
            cola += [f'tools/{m}.py' for m in nombres if m and f'tools/{m}.py' in idx]
    dentro = set(pc.ficheros(prueba, idx))
    comprobar(f'{prueba}: entran los módulos que importa', vistos <= dentro, vistos - dentro)


# Qué se ejecuta, con una API de mentira
def api_falsa(pasadas=(), marcha=(), fuera=False, rota=False):
    def consultar(ruta):
        if rota:
            raise RuntimeError('HTTP 403')
        if ruta.startswith('actions/artifacts'):
            nombre = ruta.split('name=')[1].split('&')[0]
            return {'artifacts': [{'name': nombre, 'expired': False, 'workflow_run': {
                'repository_id': 1, 'head_repository_id': 2 if fuera else 1}}] if nombre in pasadas else []}
        if ruta.startswith('actions/runs?'):
            return {'workflow_runs': [{'id': 7}] if 'in_progress' in ruta else []}
        return {'jobs': [{'name': m, 'status': 'in_progress'} for m in marcha]}
    return consultar


lista = [('codigo', 'prueba-ok-codigo-' + 'a' * 16), ('recorridos 3', 'prueba-ok-recorridos-3-' + 'b' * 16)]
filas = pc.matriz(lista, consultar=api_falsa())
comprobar('nada ha pasado: todas, y paran lo anterior', [f['prueba'] for f in filas] == ['codigo', 'recorridos 3'] and all(f['cancelar'] for f in filas), filas)
comprobar('la fila lleva el capítulo', [f['capitulo'] for f in filas] == ['', '3'], filas)
filas = pc.matriz(lista, consultar=api_falsa(pasadas=[lista[1][1]]))
comprobar('lo que ya pasó no se repite', [f['prueba'] for f in filas] == ['codigo'], filas)
comprobar('--todo repite también lo que pasó', len(pc.matriz(lista, True, api_falsa(pasadas=[a for _, a in lista]))) == 2)
comprobar('no vale lo de una bifurcación', len(pc.matriz(lista, consultar=api_falsa(pasadas=[a for _, a in lista], fuera=True))) == 2)
filas = pc.matriz(lista, consultar=api_falsa(marcha=['recorridos 3 [bbbbbbbb]', 'codigo [cccccccc]']))
comprobar('mismo contenido en marcha: espera; otro contenido: lo para', [f['cancelar'] for f in filas] == [True, False], filas)
comprobar('si la API falla, se prueba todo', len(pc.matriz(lista, consultar=api_falsa(rota=True))) == 2)

print(f'\n{fallos} fallo(s)')
sys.exit(1 if fallos else 0)
