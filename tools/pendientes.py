#!/usr/bin/env python3
"""Triaje de pendientes: lista priorizada y recomendación de la primera tarea (sin IA).

Uso:
  python3 tools/pendientes.py                 # lista priorizada + recomendación
  python3 tools/pendientes.py --comprobar     # solo valida el formato (y dice el siguiente id libre)
  python3 tools/pendientes.py --archivar      # pasa las tareas `hecha` a pendientes-archivo.md
  python3 tools/pendientes.py otro.md

Las tareas hechas viven en `pendientes-archivo.md` (T-129), para que `pendientes.md` sea corto: se leen
las dos para comprobar ids y dependencias, y en el archivo solo puede haber tareas `hecha`.

Orden (docs/ROLES.md): 1) test o compilación rota; 2) dependencias: canon -> diseño de
capítulo -> ficha -> redacción -> implementación (luego arquitectura y autor);
3) dentro de cada fase, primero la que desbloquea a más tareas; 4) la más antigua.
Una tarea "bloqueada" pasa a disponible cuando todas las que la bloquean están `hecha`.
Se marca una tarea como urgente escribiendo "TEST ROTO" o "BUILD ROTO" en su descripción.
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTADOS = ('abierta', 'en curso', 'bloqueada', 'hecha')
FASES = ['diseno-narrativo', 'diseno-capitulos', 'preparacion-pasaje', 'generacion-pasaje',
         'implementacion', 'arte', 'arquitectura', 'autor']
FILA_LARGA = 1500  # caracteres de la columna «tarea» de una tarea abierta: más es aviso, no error
CABECERA_ARCHIVO = (
    '# Pendientes: archivo\n\n'
    'Tareas `hecha` sacadas de `pendientes.md` con `python3 tools/pendientes.py --archivar` (T-129). '
    'No se editan: si algo vuelve, se abre una tarea nueva en `pendientes.md` que cite la antigua.\n\n'
    '| id | rol responsable | tarea | bloquea a | estado |\n|---|---|---|---|---|\n')
URGENTE = re.compile(r'\b(test|build|compilaci[oó]n)\s+rot[oa]\b', re.I)


def roles_validos():
    with open(os.path.join(ROOT, 'docs', 'roles.json'), encoding='utf-8') as fh:
        return set(json.load(fh)['roles']) | {'autor'}


def leer(texto):
    """Filas de la tabla: lista de dicts. Devuelve (tareas, errores)."""
    tareas, errores = [], []
    for n, linea in enumerate(texto.splitlines(), 1):
        if not re.match(r'\|\s*T-\d+', linea):
            continue
        celdas = [c.strip() for c in linea.strip().strip('|').split('|')]
        if len(celdas) != 5:
            errores.append(f'línea {n}: se esperaban 5 columnas y hay {len(celdas)}')
            continue
        id_, rol, tarea, bloquea, estado = celdas
        bloq = re.findall(r'T-\d+', bloquea)
        espera = re.findall(r'T-\d+', estado) if estado.startswith('bloqueada') else []
        tareas.append(dict(id=id_, rol=rol, tarea=tarea, bloquea=bloq, estado=estado.split('(')[0].strip(),
                           espera=espera, linea=n))
    return tareas, errores


def ruta_archivo(fichero):
    return os.path.join(os.path.dirname(os.path.abspath(fichero)), 'pendientes-archivo.md')


def leer_con_archivo(fichero):
    """(tareas, archivadas, errores): las de `fichero` y las de su pendientes-archivo.md, si existe."""
    with open(fichero, encoding='utf-8') as fh:
        tareas, errores = leer(fh.read())
    archivadas = []
    if os.path.exists(ruta_archivo(fichero)):
        with open(ruta_archivo(fichero), encoding='utf-8') as fh:
            archivadas, e = leer(fh.read())
        errores += [f'archivo, {x}' for x in e]
        errores += [f'{t["id"]}: está en el archivo sin estar `hecha`' for t in archivadas if t['estado'] != 'hecha']
    return tareas, archivadas, errores


def siguiente_id(tareas):
    return f'T-{max([int(t["id"][2:]) for t in tareas] or [0]) + 1:03d}'


def avisos(tareas):
    return [f'{t["id"]}: la descripción tiene {len(t["tarea"])} caracteres (más de {FILA_LARGA}); '
            'deja una o dos frases y lleva el detalle al diseño, la ficha o un informe'
            for t in tareas if t['estado'] != 'hecha' and len(t['tarea']) > FILA_LARGA]


def archivar(fichero):
    """Mueve las filas `hecha` de `fichero` al final de su archivo. Devuelve cuántas movió."""
    with open(fichero, encoding='utf-8') as fh:
        lineas = fh.read().split('\n')
    hechas, resto = [], []
    for linea in lineas:
        t, _ = leer(linea)
        (hechas if t and t[0]['estado'] == 'hecha' else resto).append(linea)
    if not hechas:
        return 0
    destino = ruta_archivo(fichero)
    previo = open(destino, encoding='utf-8').read() if os.path.exists(destino) else CABECERA_ARCHIVO
    with open(destino, 'w', encoding='utf-8') as fh:
        fh.write(previo.rstrip('\n') + '\n' + '\n'.join(hechas) + '\n')
    with open(fichero, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(resto))
    return len(hechas)


def validar(tareas, errores, roles):
    ids = [t['id'] for t in tareas]
    for i in {x for x in ids if ids.count(x) > 1}:
        errores.append(f'id repetido: {i}')
    for t in tareas:
        if t['rol'] not in roles:
            errores.append(f'{t["id"]}: rol desconocido «{t["rol"]}»')
        if t['estado'] not in ESTADOS:
            errores.append(f'{t["id"]}: estado «{t["estado"]}» no válido ({", ".join(ESTADOS)})')
        for ref in t['bloquea'] + t['espera']:
            if ref not in ids:
                errores.append(f'{t["id"]}: hace referencia a {ref}, que no existe')
    return errores


def bloqueadores(tareas):
    """id -> ids que lo bloquean (por la columna 'bloquea a' o por 'bloqueada (T-x)')."""
    b = {t['id']: set(t['espera']) for t in tareas}
    for t in tareas:
        for destino in t['bloquea']:
            b.setdefault(destino, set()).add(t['id'])
    return b


def desbloquea_total(tid, tareas):
    """Cuántas tareas pendientes dependen (directa o indirectamente) de `tid`."""
    hijos = {t['id']: set(t['bloquea']) for t in tareas}
    vistos, pila = set(), list(hijos.get(tid, ()))
    while pila:
        x = pila.pop()
        if x not in vistos:
            vistos.add(x)
            pila.extend(hijos.get(x, ()))
    hechas = {t['id'] for t in tareas if t['estado'] == 'hecha'}
    return len(vistos - hechas)


def priorizar(tareas):
    """(disponibles ordenadas, bloqueadas). Las hechas se descartan."""
    hechas = {t['id'] for t in tareas if t['estado'] == 'hecha'}
    bloq = bloqueadores(tareas)
    disponibles, bloqueadas = [], []
    for t in tareas:
        if t['estado'] == 'hecha':
            continue
        pendientes = sorted(bloq.get(t['id'], set()) - hechas)
        if pendientes:
            bloqueadas.append((t, pendientes))
        else:
            disponibles.append(t)

    def clave(t):
        fase = FASES.index(t['rol']) if t['rol'] in FASES else len(FASES)
        return (0 if URGENTE.search(t['tarea']) else 1,
                0 if t['estado'] == 'en curso' else 1,
                fase, -desbloquea_total(t['id'], tareas), int(t['id'][2:]))
    return sorted(disponibles, key=clave), bloqueadas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('fichero', nargs='?', default=os.path.join(ROOT, 'pendientes.md'))
    ap.add_argument('--comprobar', action='store_true')
    ap.add_argument('--archivar', action='store_true')
    a = ap.parse_args()
    if a.archivar:
        n = archivar(a.fichero)
        print(f'Archivadas {n} tareas hechas en {os.path.relpath(ruta_archivo(a.fichero), ROOT)}.')
    vivas, archivadas, errores = leer_con_archivo(a.fichero)
    tareas = vivas + archivadas
    errores = validar(tareas, errores, roles_validos())
    if errores:
        print('pendientes.md tiene errores:')
        for e in errores:
            print(f'   - {e}')
        return 1
    for aviso in avisos(vivas):
        print(f'AVISO {aviso}')
    if a.comprobar or a.archivar:
        print(f'OK: {len(vivas)} tareas en pendientes.md y {len(archivadas)} en el archivo, formato correcto. '
              f'Siguiente id libre: {siguiente_id(tareas)}.')
        return 0
    libres, bloqueadas = priorizar(tareas)
    print('DISPONIBLES (por prioridad)')
    for i, t in enumerate(libres, 1):
        extra = f'  [desbloquea {desbloquea_total(t["id"], tareas)}]' if desbloquea_total(t['id'], tareas) else ''
        print(f'  {i}. {t["id"]}  {t["rol"]:<18} {t["estado"]:<9} {t["tarea"][:90]}{extra}')
    if bloqueadas:
        print('\nBLOQUEADAS')
        for t, esperando in bloqueadas:
            print(f'  -  {t["id"]}  {t["rol"]:<18} espera a {", ".join(esperando)}: {t["tarea"][:70]}')
    if libres:
        p = libres[0]
        print(f'\nRECOMENDACIÓN: abre una sesión nueva con\n   Rol: {p["rol"]}. Tarea: {p["id"]}')
    else:
        print('\nNo hay tareas disponibles.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
