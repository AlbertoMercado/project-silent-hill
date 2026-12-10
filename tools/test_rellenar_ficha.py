#!/usr/bin/env python3
"""Pruebas de tools/rellenar_ficha.py: rellena las tres secciones, conserva el resto y falla cuando debe.

Uso: python3 tools/test_rellenar_ficha.py     (código de salida 0 = todo bien)
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rellenar_ficha as rf  # noqa: E402

FICHA = """---
id: cap9/prueba
capitulo: 9
estado: preparada
---
## Narración
<!-- Texto del autor. -->
Samantha entra.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje. -->

## AÑADIDOS
<!-- Uno por línea. -->

## DUDAS
<!-- Dudas abiertas. -->
- RESUELTA (autor): a.
"""

fallos = 0


def comprobar(nombre, condicion):
    global fallos
    print(('OK    ' if condicion else 'FALLA ') + nombre)
    if not condicion:
        fallos += 1


def carpeta(txt='Samantha entra. Huele a polvo.\n', add='- «Huele a polvo» (olor).\n', dud='- RESUELTA (autor): a.\n'):
    d = tempfile.mkdtemp()
    for ext, contenido in (('txt', txt), ('add', add), ('dud', dud)):
        if contenido is not None:
            with open(os.path.join(d, f'prueba.{ext}'), 'w', encoding='utf-8') as f:
                f.write(contenido)
    return d


def falla(texto, d, estado=None):
    try:
        rf.rellenar(texto, d, 'prueba', estado)
    except rf.ErrorFicha:
        return True
    return False


r = rf.rellenar(FICHA, carpeta(), 'prueba')
comprobar('rellena «Narración enriquecida» tras su comentario',
          '## Narración enriquecida\n<!-- Lo rellena generacion-pasaje. -->\nSamantha entra. Huele a polvo.\n\n## AÑADIDOS' in r)
comprobar('rellena AÑADIDOS', '<!-- Uno por línea. -->\n- «Huele a polvo» (olor).\n\n## DUDAS' in r)
comprobar('rellena DUDAS al final del fichero, con un salto de línea final',
          r.endswith('<!-- Dudas abiertas. -->\n- RESUELTA (autor): a.\n'))
comprobar('no toca «Narración» ni el estado', '<!-- Texto del autor. -->\nSamantha entra.\n\n## Narración enriquecida' in r
          and 'estado: preparada' in r)
comprobar('aplicar dos veces da lo mismo', rf.rellenar(r, carpeta(), 'prueba') == r)
comprobar('--estado cambia el frontmatter', 'estado: enriquecida\n' in rf.rellenar(FICHA, carpeta(), 'prueba', 'enriquecida'))
comprobar('falla con un estado desconocido', falla(FICHA, carpeta(), 'enriquezida'))
comprobar('falla si falta el .add', falla(FICHA, carpeta(add=None)))
comprobar('falla si una sección no tiene comentario',
          falla(FICHA.replace('<!-- Uno por línea. -->\n', ''), carpeta()))
comprobar('falla si falta una sección', falla(FICHA.replace('## DUDAS', '## OTRA'), carpeta()))

d = carpeta()
ficha = os.path.join(d, 'prueba.md')
copia = os.path.join(d, 'copia.md')
with open(ficha, 'w', encoding='utf-8') as f:
    f.write(FICHA)
codigo = rf.main([ficha, d, '--salida', copia])
with open(ficha, encoding='utf-8') as f:
    original = f.read()
with open(copia, encoding='utf-8') as f:
    borrador = f.read()
comprobar('con --salida escribe la copia y no la ficha', codigo == 0 and original == FICHA and 'Huele a polvo' in borrador)

print(f'\n{fallos} fallo(s)' if fallos else '\nTodo bien.')
sys.exit(1 if fallos else 0)
