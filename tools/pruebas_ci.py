#!/usr/bin/env python3
"""Qué pruebas con navegador tiene que ejecutar la CI: solo las que no han pasado ya con el mismo contenido.

Cada prueba tiene una **huella**: el resumen de todos los ficheros que pueden cambiar su resultado (los que entran en el
HTML, el dorado, el propio test y el workflow, que fija las versiones de Tweego y Playwright). Cuando una prueba pasa,
la CI guarda un artefacto vacío con su nombre y su huella (`prueba-ok-<prueba>-<huella>`), que se ve desde cualquier
rama. Si esa huella ya pasó, no se repite; si cambia un solo fichero, la huella es otra y se prueba. Una prueba que
falla no deja artefacto: se repite en cada subida hasta que pase.

Pruebas: `codigo` (las cinco piezas comunes) y `recorridos N`, una por capítulo migrado (con `fuente/_historia.twee` y
sin `deployment/`).

Uso:
  python3 tools/pruebas_ci.py                       # en local: cada prueba con su huella (de lo que hay en el índice de git)
  python3 tools/pruebas_ci.py --ficheros "recorridos 3"   # qué ficheros entran en su huella
  python3 tools/pruebas_ci.py --matriz [--todo]     # en la CI: escribe la matriz de pruebas pendientes en $GITHUB_OUTPUT
  python3 tools/pruebas_ci.py --paso <artefacto>    # en la CI: escribe paso=true|false (si ya ha pasado) en $GITHUB_OUTPUT

`--todo` las pide todas, hayan pasado o no. Necesita `gh` con permiso de lectura de Actions; si la consulta falla, la
prueba se ejecuta: ante la duda, se prueba. Prueba: `python3 tools/test_pruebas_ci.py`.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.parse

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jugar_capitulo import carpetas  # noqa: E402  (las mismas carpetas que tools/build.sh)

COMUNES = ['.github/workflows/build.yml', 'tools/storyformats/']
CODIGO = COMUNES + ['shared/', 'tests/codigo/', 'tests/codigo_reaccion/', 'tests/combinaciones/', 'tests/verdad/',
                    'tests/juego/', 'tests/aviso/', 'tools/test_codigo.py', 'tools/test_codigo_reaccion.py',
                    'tools/test_verdad.py', 'tools/test_juego.py', 'tools/test_aviso.py']


def indice(raiz=RAIZ):
    """{ruta: resumen de su contenido} de lo que hay en el índice de git (en la CI, el commit)."""
    r = subprocess.run(['git', '-c', 'core.quotepath=off', 'ls-files', '-s', '-z'], cwd=raiz, capture_output=True,
                       text=True, check=True)
    sal = {}
    for linea in r.stdout.split('\0'):
        if linea:
            datos, ruta = linea.split('\t', 1)
            sal[ruta] = datos.split()[0] + datos.split()[1]     # modo y contenido
    return sal


def capitulos(rutas):
    """Capítulos migrados: los que tienen test de recorridos."""
    caps = [int(m.group(1)) for r in rutas if (m := re.fullmatch(r'Capitulo (\d+)/fuente/_historia\.twee', r))]
    return sorted(n for n in caps if not any(r.startswith(f'Capitulo {n}/deployment/') for r in rutas))


def prefijos(prueba):
    """Ficheros y carpetas (acabadas en «/») que pueden cambiar el resultado de una prueba."""
    if prueba == 'codigo':
        return CODIGO
    n = int(prueba.split()[1])
    pre = COMUNES + [os.path.relpath(c, RAIZ) + '/' for c in carpetas(n)]
    pre += ['tools/build.sh', 'tools/test_recorridos.py', f'tests/dorado/capitulo-{n}.json', f'tests/semillas/capitulo-{n}.json']
    if n >= 3:      # las claves de entrada salen de aquí (_claves_cap3)
        pre += ['tools/test_codigo.py']
    return pre


def ficheros(prueba, rutas):
    pre = prefijos(prueba)
    sal = [r for r in rutas if any(r.startswith(p) if p.endswith('/') else r == p for p in pre)]
    if prueba == 'codigo':      # test_codigo_reaccion.py mira qué capítulos hay, no su texto
        sal += [r for r in rutas if re.fullmatch(r'Capitulo \d+/fuente/_historia\.twee', r)]
    return sorted(sal)


def huella(prueba, idx):
    h = hashlib.sha256()
    for r in ficheros(prueba, idx):
        h.update(f'{r}\0{idx[r]}\n'.encode())
    return h.hexdigest()[:16]


def pruebas(idx):
    """[(prueba, artefacto)]"""
    return [(p, f'prueba-ok-{p.replace(" ", "-")}-{huella(p, idx)}')
            for p in ['codigo'] + [f'recorridos {n}' for n in capitulos(idx)]]


def api(ruta):
    r = subprocess.run(['gh', 'api', f'repos/{os.environ["GITHUB_REPOSITORY"]}/{ruta}'], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip())
    return json.loads(r.stdout)


def ya_paso(artefacto, consultar=api):
    """Si hay un artefacto vigente con ese nombre, creado desde este repositorio (no desde una bifurcación)."""
    try:
        datos = consultar(f'actions/artifacts?name={artefacto}&per_page=100')
        return any(a['name'] == artefacto and not a['expired']
                   and a['workflow_run']['head_repository_id'] == a['workflow_run']['repository_id']
                   for a in datos['artifacts'])
    except (RuntimeError, KeyError, TypeError, ValueError) as e:
        print(f'::warning::No se pudo consultar {artefacto} ({e}): se ejecuta')
        return False


def en_marcha(rama, consultar=api):
    """Nombres de los trabajos sin terminar de las otras ejecuciones de esta rama."""
    nombres = set()
    try:
        for estado in ('in_progress', 'queued'):
            for r in consultar(f'actions/runs?branch={urllib.parse.quote(rama)}&status={estado}&per_page=20')['workflow_runs']:
                if str(r['id']) != os.environ.get('GITHUB_RUN_ID'):
                    nombres |= {j['name'] for j in consultar(f'actions/runs/{r["id"]}/jobs?per_page=100')['jobs']
                                if j['status'] != 'completed'}
    except (RuntimeError, KeyError, TypeError, ValueError) as e:
        print(f'::warning::No se pudo ver qué hay en marcha ({e})')
    return nombres


def matriz(lista, todo=False, consultar=api, rama=''):
    """Una fila por prueba pendiente. `cancelar`: si se para la prueba en marcha de la misma rama. No se para si está
    probando este mismo contenido: la nueva espera y, si aquella pasa, no la repite."""
    pendientes = [(p, a) for p, a in lista if todo or not ya_paso(a, consultar)]
    marcha = en_marcha(rama, consultar) if pendientes else set()
    filas = []
    for p, a in pendientes:
        nombre = f'{p} [{a[-16:][:8]}]'
        filas.append({'prueba': p, 'capitulo': p.split()[1] if ' ' in p else '', 'nombre': nombre, 'artefacto': a,
                      'cancelar': nombre not in marcha})
    return filas


def salida(linea):
    print(linea)
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as f:
            f.write(linea + '\n')


def main(args):
    if args[:1] == ['--paso'] and len(args) == 2:
        salida('paso=' + ('true' if ya_paso(args[1]) else 'false'))
        return 0
    idx = indice()
    if args[:1] == ['--ficheros'] and len(args) == 2:
        print('\n'.join(ficheros(args[1], idx)))
        return 0
    lista = pruebas(idx)
    if args[:1] == ['--matriz']:
        filas = matriz(lista, '--todo' in args, rama=os.environ.get('GITHUB_HEAD_REF') or os.environ.get('GITHUB_REF_NAME', ''))
        toca = {f['prueba'] for f in filas}
        for p, a in lista:
            print(f'{"PROBAR " if p in toca else "ya pasó"}  {p}  ({a})')
        salida('matriz=' + json.dumps({'include': filas}))
        salida('hay=' + ('true' if filas else 'false'))
        return 0
    if args:
        print(__doc__)
        return 2
    for p, a in lista:
        print(f'{p:14} {a}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
