#!/usr/bin/env python3
"""Pruebas de tools/comprobar_rol.py: rutas válidas/ajenas, coherencia con prompts y repo git de prueba.

Uso: python3 tools/test_comprobar_rol.py     (código de salida 0 = todo bien)
"""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_rol as cr  # noqa: E402

CFG = cr.cargar()
fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


def prueba_rutas(rol, rutas, esperadas):
    malas = cr.infractoras(rol, rutas, CFG)
    comprobar(f'{rol}: {rutas} -> fuera de rol {esperadas}', malas == sorted(esperadas), malas)


# --- Rutas: casos válidos y ajenos --------------------------------------
prueba_rutas('diseno-narrativo', ['bible/personajes/marta.md', 'pendientes.md'], [])
prueba_rutas('diseno-narrativo', ['bible/estilo.md', 'Capitulo 2/fuente/planta3.twee'], ['Capitulo 2/fuente/planta3.twee'])
prueba_rutas('arquitectura', ['tools/build.sh', 'docs/ROLES.md', '.github/workflows/build.yml', 'tests/dorado/capitulo-1.json'], [])
prueba_rutas('arquitectura', ['bible/estilo.md', 'diseno/cap3/fichas/hall.md'], ['bible/estilo.md', 'diseno/cap3/fichas/hall.md'])
prueba_rutas('diseno-capitulos', ['diseno/cap3/diseno.md', 'diseno/cap3/fichas/hall.md'], [])
prueba_rutas('diseno-capitulos', ['diseno/cap3/esquema-autor.md', 'diseno/verdad/fragmento-1-pagina-1.md'], [])
prueba_rutas('implementacion', ['shared/verdad/fragmento-1.twee', 'diseno/verdad/fragmento-1-pagina-1.md'], [])
prueba_rutas('implementacion', ['shared/logic/verdad.twee'], ['shared/logic/verdad.twee'])
prueba_rutas('implementacion', ['shared/comun/game_over.twee', 'diseno/comun/game-over.md'], [])
prueba_rutas('implementacion', ['shared/juego/juego.twee'], ['shared/juego/juego.twee'])
prueba_rutas('implementacion', ['shared/aviso/aviso.twee', 'diseno/comun/aviso-contenido.md'], [])
prueba_rutas('implementacion', ['shared/logic/aviso.twee'], ['shared/logic/aviso.twee'])
prueba_rutas('diseno-capitulos', ['diseno/comun/game-over.md'], [])
prueba_rutas('arquitectura', ['shared/juego/juego.twee', 'shared/juego/hud.css'], [])
prueba_rutas('diseno-narrativo', ['diseno/verdad/fragmento-1-pagina-1.md'], ['diseno/verdad/fragmento-1-pagina-1.md'])
prueba_rutas('diseno-capitulos', ['Capitulo 3/fuente/hall.twee'], ['Capitulo 3/fuente/hall.twee'])
prueba_rutas('preparacion-pasaje', ['diseno/cap3/fichas/hall.md'], [])
prueba_rutas('preparacion-pasaje', ['diseno/cap3/diseno.md'], ['diseno/cap3/diseno.md'])
prueba_rutas('preparacion-pasaje', ['diseno/cap3/esquema-autor.md'], ['diseno/cap3/esquema-autor.md'])
prueba_rutas('generacion-pasaje', ['diseno/cap3/fichas/hall.md', 'pendientes.md'], [])
prueba_rutas('generacion-pasaje', ['bible/estilo.md'], ['bible/estilo.md'])
prueba_rutas('implementacion', ['Capitulo 3/fuente/hall.twee', 'tests/dorado/capitulo-3.json', 'diseno/cap3/fichas/hall.md'], [])
prueba_rutas('implementacion', ['tools/build.sh', 'bible/lugares/hall.md'], ['tools/build.sh', 'bible/lugares/hall.md'])
prueba_rutas('implementacion', ['web/index.html', 'Concept Art/a.png'], ['web/index.html', 'Concept Art/a.png'])
prueba_rutas('arte', ['Concept Art/Posters/Capitulo 3/a.png', 'diseno/arte/registro.md', 'diseno/arte/personajes/marta.md',
                      'diseno/arte/estilo.md', 'diseno/arte/README.md', 'pendientes.md'], [])
prueba_rutas('arte', ['bible/personajes/marta.md', 'tools/prompt_arte.py', 'web/index.html'],
             ['bible/personajes/marta.md', 'tools/prompt_arte.py', 'web/index.html'])
prueba_rutas('diseno-narrativo', ['diseno/arte/personajes/marta.md'], ['diseno/arte/personajes/marta.md'])
prueba_rutas('arquitectura', ['tools/prompt_arte.py', 'diseno/arte/estilo.md'], ['diseno/arte/estilo.md'])

BORRADORES = ['diseno/_borrador-cap5.md', 'diseno/verdad/_borrador-fragmento-3.md']   # T-209
prueba_rutas('diseno-capitulos', BORRADORES, [])
prueba_rutas('diseno-narrativo', BORRADORES, [])
prueba_rutas('diseno-narrativo', ['diseno/cap4/diseno.md', 'diseno/_plantilla.md'], ['diseno/cap4/diseno.md', 'diseno/_plantilla.md'])
prueba_rutas('implementacion', ['diseno/_borrador-cap5.md'], ['diseno/_borrador-cap5.md'])
prueba_rutas('arquitectura', ['diseno/_borrador-cap5.md'], ['diseno/_borrador-cap5.md'])

# --- Coherencia: un prompt de rol por cada rol de roles.json ----------------
prompts = {f[:-3] for f in os.listdir(os.path.join(cr.ROOT, 'prompts', 'roles')) if f.endswith('.md')}
comprobar('roles.json y prompts/roles/ tienen los mismos roles', prompts == set(CFG['roles']), (prompts ^ set(CFG['roles'])))

# --- Repo git de prueba: working tree, nuevos y commits con --contra ----------
def git(*args, cwd):
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', *args], cwd=cwd, check=True, capture_output=True)


with tempfile.TemporaryDirectory() as d:
    git('init', '-q', cwd=d)
    for ruta in ('bible/estilo.md', 'tools/x.py'):
        os.makedirs(os.path.join(d, os.path.dirname(ruta)), exist_ok=True)
        open(os.path.join(d, ruta), 'w').write('a\n')
    git('add', '-A', cwd=d)
    git('commit', '-q', '-m', 'base', cwd=d)
    git('tag', 'base', cwd=d)
    comprobar('repo limpio: sin cambios', cr.rutas_cambiadas(d) == set())
    open(os.path.join(d, 'bible/estilo.md'), 'w').write('b\n')
    open(os.path.join(d, 'nuevo.txt'), 'w').write('n\n')
    cambiadas = cr.rutas_cambiadas(d)
    comprobar('detecta modificado y nuevo', cambiadas == {'bible/estilo.md', 'nuevo.txt'}, cambiadas)
    comprobar('arquitectura no puede tocar bible/', 'bible/estilo.md' in cr.infractoras('arquitectura', cambiadas, CFG))
    git('add', '-A', cwd=d)
    git('commit', '-q', '-m', 'cambio', cwd=d)
    comprobar('tras commit, sin --contra no hay cambios', cr.rutas_cambiadas(d) == set())
    comprobar('con --contra ve los commits', cr.rutas_cambiadas(d, 'base') == {'bible/estilo.md', 'nuevo.txt'}, cr.rutas_cambiadas(d, 'base'))
    # T-150: git escapa entre comillas las rutas con tildes (core.quotepath); deben llegar tal cual
    con_tilde = 'Concept Art/Escenas/Justin & Samantha - Cafetería v1.0.png'
    os.makedirs(os.path.join(d, 'Concept Art/Escenas'), exist_ok=True)
    open(os.path.join(d, con_tilde), 'w').write('png\n')
    nuevas = cr.rutas_cambiadas(d)
    comprobar('ruta nueva con tilde, sin escapar', nuevas == {con_tilde}, nuevas)
    comprobar('arte puede tocar una ruta con tilde', cr.infractoras('arte', nuevas, CFG) == [], cr.infractoras('arte', nuevas, CFG))
    git('add', '-A', cwd=d)
    git('commit', '-q', '-m', 'tilde', cwd=d)
    con_contra = cr.rutas_cambiadas(d, 'base')
    comprobar('con --contra, ruta con tilde sin escapar', con_tilde in con_contra, con_contra)

print(f'\n{"TODO CORRECTO" if not fallos else str(fallos) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
