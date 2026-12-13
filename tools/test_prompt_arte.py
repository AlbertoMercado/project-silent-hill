#!/usr/bin/env python3
"""Pruebas de tools/prompt_arte.py (guía de arte). Uso: python3 tools/test_prompt_arte.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import prompt_arte as pa  # noqa: E402

fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


ESTILO = ('## anime\n```\nANIME\n```\n## hoja\n```\nHOJA\n```\n## dibujo-justin\n```\nCARBON\n```\n'
          '## siempre\n```\nSIEMPRE\n```\n')
with tempfile.TemporaryDirectory() as d:
    os.makedirs(os.path.join(d, 'personajes'))
    open(os.path.join(d, 'estilo.md'), 'w').write(ESTILO)
    open(os.path.join(d, 'personajes', 'ana.md'), 'w').write(
        '---\nid: ana\nestado: aprobada\n---\n## Descripción\n```\nANA DESC\n```\n## Referencias\n- README.md\n## Nunca\n- x\n')
    open(os.path.join(d, 'personajes', 'eva.md'), 'w').write(
        '---\nid: eva\nestado: preguntas\n---\n## Descripción\n```\n(se escribe con las respuestas)\n```\n')
    open(os.path.join(d, 'personajes', 'luz.md'), 'w').write(
        '---\nid: luz\nestado: borrador\n---\n## Descripción\n```\nLUZ DESC\n```\n## Referencias\n- no/existe.png\n')
    p, refs, av, err = pa.montar('anime', ['ana'], 'in the hall', 'close-up', arte=d)
    comprobar('orden: estilo, personaje, escena, encuadre, siempre',
              p.split('\n\n') == ['ANIME', 'ANA DESC', 'Scene: in the hall', 'Framing: close-up', 'SIEMPRE'], p)
    comprobar('referencias de la ficha', refs == ['README.md'] and not av and not err, (refs, av, err))
    p, _, _, _ = pa.montar('hoja', ['ana'], arte=d)
    comprobar('hoja lleva anime delante', p.startswith('ANIME\n\nHOJA'), p)
    p, _, _, _ = pa.montar('dibujo-justin', [], 'a cat', arte=d)
    comprobar('dibujo-justin va sin anime', p.startswith('CARBON') and 'ANIME' not in p, p)
    _, _, _, err = pa.montar('acuarela', ['ana'], arte=d)
    comprobar('estilo inexistente: error', bool(err), err)
    _, _, _, err = pa.montar('anime', ['eva'], arte=d)
    comprobar('ficha sin descripción: error', any('eva' in e for e in err), err)
    _, _, _, err = pa.montar('anime', ['nadie'], arte=d)
    comprobar('ficha inexistente: error', any('nadie' in e for e in err), err)
    _, _, av, err = pa.montar('anime', ['luz'], arte=d)
    comprobar('ficha sin aprobar y referencia que no existe: avisos', not err and len(av) == 2, (av, err))

for e in ('anime', 'hoja', 'poster', 'dibujo-justin'):
    _, _, _, err = pa.montar(e, ['samantha', 'cheshire', 'marta', 'hartmann', 'justin'])
    comprobar(f'guía real: estilo {e} con las fichas con descripción', not err, err)
_, refs, av, _ = pa.montar('anime', ['samantha', 'cheshire', 'marta', 'hartmann', 'justin'])
comprobar('guía real: todas las referencias existen', not [a for a in av if 'no existe' in a], av)

print(f'\n{"TODO CORRECTO" if not fallos else str(fallos) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
