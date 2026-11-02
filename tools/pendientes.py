#!/usr/bin/env python3
"""Triaje de pendientes: lista priorizada y recomendación de la primera tarea (sin IA).

Uso:
  python3 tools/pendientes.py                 # lista priorizada + recomendación
  python3 tools/pendientes.py --comprobar     # solo valida el formato de pendientes.md
  python3 tools/pendientes.py otro.md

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
         'implementacion', 'arquitectura', 'autor']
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
    a = ap.parse_args()
    with open(a.fichero, encoding='utf-8') as fh:
        tareas, errores = leer(fh.read())
    errores = validar(tareas, errores, roles_validos())
    if errores:
        print('pendientes.md tiene errores:')
        for e in errores:
            print(f'   - {e}')
        return 1
    if a.comprobar:
        print(f'OK: {len(tareas)} tareas, formato correcto.')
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
