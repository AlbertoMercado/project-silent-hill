#!/usr/bin/env python3
"""Comprueba que una sesión solo ha tocado las rutas de su rol (docs/roles.json).

Uso:
  python3 tools/comprobar_rol.py diseno-narrativo                  # cambios sin commitear (staged, sin stage y nuevos)
  python3 tools/comprobar_rol.py implementacion --contra origin/master   # además, los commits desde esa referencia
  python3 tools/comprobar_rol.py --roles                           # lista los roles

Falla (código 1) si algún fichero modificado, añadido, borrado o renombrado queda fuera
de las rutas permitidas del rol. `pendientes.md` y `pendientes-archivo.md` los puede tocar cualquier rol (`comunes` de `docs/roles.json`).
Limitación: comprueba rutas, no contenido; que preparacion-pasaje toque solo «Narración»
dentro de una ficha no se puede ver aquí (lo cubre la revisión del diff).
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = os.path.join(ROOT, 'docs', 'roles.json')


def glob_a_regex(patron):
    """`**` cruza carpetas; `*` no cruza `/`."""
    out, i = '', 0
    while i < len(patron):
        if patron.startswith('**', i):
            out += '.*'
            i += 2
        elif patron[i] == '*':
            out += '[^/]*'
            i += 1
        else:
            out += re.escape(patron[i])
            i += 1
    return re.compile('^' + out + '$')


def cargar(config=CONFIG):
    with open(config, encoding='utf-8') as fh:
        return json.load(fh)


def infractoras(rol, rutas, cfg):
    """Rutas de `rutas` que el rol no puede tocar."""
    if rol not in cfg['roles']:
        raise SystemExit(f'Rol desconocido: {rol}. Roles: {", ".join(cfg["roles"])}')
    permitidas = [glob_a_regex(p) for p in cfg['roles'][rol] + cfg.get('comunes', [])]
    return sorted(r for r in rutas if not any(p.match(r) for p in permitidas))


def git(args, cwd):
    # core.quotepath=off: sin él, git devuelve las rutas con tildes escapadas y entre comillas (T-150)
    r = subprocess.run(['git', '-c', 'core.quotepath=off'] + args, cwd=cwd, capture_output=True, text=True,
                       encoding='utf-8')
    if r.returncode != 0:
        raise SystemExit(f'git {" ".join(args)} falló: {r.stderr.strip()}')
    return [l for l in r.stdout.splitlines() if l]


def rutas_cambiadas(cwd=ROOT, contra=None):
    """Ficheros cambiados: working tree + staged + nuevos (+ commits desde `contra`)."""
    rutas = set(git(['diff', '--name-only', '--no-renames', 'HEAD'], cwd))
    rutas |= set(git(['ls-files', '--others', '--exclude-standard'], cwd))
    if contra:
        rutas |= set(git(['diff', '--name-only', '--no-renames', f'{contra}...HEAD'], cwd))
    return rutas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('rol', nargs='?')
    ap.add_argument('--contra', metavar='REF', help='incluye también los commits desde REF')
    ap.add_argument('--roles', action='store_true')
    a = ap.parse_args()
    cfg = cargar()
    if a.roles or not a.rol:
        print('\n'.join(cfg['roles']))
        return 0
    rutas = rutas_cambiadas(ROOT, a.contra)
    malas = infractoras(a.rol, rutas, cfg)
    if not rutas:
        print(f'OK ({a.rol}): no hay cambios.')
        return 0
    if malas:
        print(f'FUERA DE ROL ({a.rol}): estos ficheros no son de este rol')
        for r in malas:
            print(f'   - {r}')
        print('Revierte el cambio o anótalo en pendientes.md para el rol que corresponda.')
        return 1
    print(f'OK ({a.rol}): {len(rutas)} fichero(s), todos dentro del rol.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
