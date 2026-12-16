#!/usr/bin/env python3
"""Pruebas de tools/etiquetar_dialogos.py. Uso: python3 tools/test_etiquetar_dialogos.py"""
import io
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etiquetar_dialogos as ed  # noqa: E402

fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


PASAJE = '\n'.join([
    ':: Prueba [escena]',
    '<!-- lee: — | escribe: -->—Pues conozco un modo.',
    'Samantha la mira.',
    '—¿Quién eres?',
    '(if: _x)[—No… no puede ser…]\\',
    '(else:)[—¿Qué es eso…?]',
    '(text-colour:yellow)[Samantha:] —Ya etiquetada.',
    'Una frase —con raya— en medio.',
])
FICHA = '\n'.join(['—¿Quién eres?', '*Con la mujer:* —No… no puede ser…', '—Otra cosa.', '—Pues conozco un modo.'])

with tempfile.TemporaryDirectory() as d:
    tw = os.path.join(d, 'p.twee')
    fichas = os.path.join(d, 'fichas')
    os.mkdir(fichas)
    with open(tw, 'w', encoding='utf-8') as fh:
        fh.write(PASAJE)
    with open(os.path.join(fichas, 'p.md'), 'w', encoding='utf-8') as fh:
        fh.write(FICHA)

    out = io.StringIO()
    n = ed.listar([tw], out)
    filas = out.getvalue().splitlines()
    comprobar('listar encuentra 4 diálogos (raya inicial, tras -->, tras if y else)', n == 4, filas)
    comprobar('listar se salta la ya etiquetada y la raya en medio', not any(':7\t' in f or ':8\t' in f for f in filas))

    asign = '\n'.join(f.replace('\t?\t', '\t' + c + '\t') for f, c in zip(filas, ['C', 'S', 'S', 'S']))
    mapa, err = ed.leer_asignacion(asign, base=d)
    comprobar('asignación válida', not err, err)

    _, err = ed.leer_asignacion(filas[0].replace('\t?\t', '\tZZ\t'), base=d)
    comprobar('clave desconocida es error', err and 'desconocida' in err[0], err)
    _, err = ed.leer_asignacion(filas[1].replace('—¿Quién', '—¿Dónde').replace('\t?\t', '\tS\t'), base=d)
    comprobar('texto que no casa es error', err and 'ya no es' in err[0], err)

    n_p, n_f, avisos = ed.aplicar(mapa, [fichas], prueba=True)
    with open(tw, encoding='utf-8') as fh:
        comprobar('--prueba no escribe', fh.read() == PASAJE)

    n_p, n_f, avisos = ed.aplicar(mapa, [fichas])
    with open(tw, encoding='utf-8') as fh:
        res = fh.read().split('\n')
    comprobar('4 líneas de pasaje y 3 de ficha', (n_p, n_f) == (4, 3), (n_p, n_f))
    comprobar('etiqueta tras el comentario', res[1].endswith('-->(text-colour:purple)[Cheshire: ] —Pues conozco un modo.'), res[1])
    comprobar('etiqueta al principio', res[3] == '(text-colour:yellow)[Samantha:] —¿Quién eres?', res[3])
    comprobar('etiqueta dentro del gancho', res[4] == '(if: _x)[(text-colour:yellow)[Samantha:] —No… no puede ser…]\\', res[4])
    with open(os.path.join(fichas, 'p.md'), encoding='utf-8') as fh:
        fic = fh.read().split('\n')
    comprobar('ficha tras la condición en cursiva', fic[1] == '*Con la mujer:* (text-colour:yellow)[Samantha:] —No… no puede ser…', fic[1])
    comprobar('ficha: lo que no está asignado no se toca', fic[2] == '—Otra cosa.', fic[2])

    with open(tw, 'w', encoding='utf-8') as fh:
        fh.write('—Hola.\n—Hola.\n')
    mapa, _ = ed.leer_asignacion(f'{tw}:1\tS\t—Hola.\n{tw}:2\tC\t—Hola.', base=d)
    with open(os.path.join(fichas, 'p.md'), 'w', encoding='utf-8') as fh:
        fh.write('—Hola.')
    _, n_f, avisos = ed.aplicar(mapa, [fichas])
    comprobar('mismo diálogo con dos hablantes: aviso y ficha sin tocar', avisos and n_f == 0, (avisos, n_f))

comprobar('las claves usan los colores de bible/estilo.md', all(
    c in open(os.path.join(ed.ROOT, 'bible', 'estilo.md'), encoding='utf-8').read()
    for c in ('#ff69b4', '#c0803a', '#7a5c00', '#cece3b')))

# T-155: diálogo justo detrás del cierre de un bloque `{ }`, como el puente «}—¡Espera!» de la 207
with tempfile.TemporaryDirectory() as d:
    tw = os.path.join(d, 'llave.twee')
    with open(tw, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join([
            ':: Prueba',
            '}—¡Espera! —Cheshire se detiene a unos pasos.',
            '}(if: _x)[—Hola.]',
            '}Samantha saca un papel —con raya— del bolsillo.',
            '}(text-colour:purple)[Cheshire: ] —Ya etiquetada.',
        ]))
    out = io.StringIO()
    n = ed.listar([tw], out)
    filas = out.getvalue().splitlines()
    comprobar('tras «}»: encuentra la raya y el if, no la narración ni la etiquetada',
              n == 2 and ':2\t' in filas[0] and ':3\t' in filas[1], filas)
    mapa, err = ed.leer_asignacion('\n'.join(f.replace('\t?\t', '\tC\t') for f in filas), base=d)
    ed.aplicar(mapa)
    with open(tw, encoding='utf-8') as fh:
        lineas = fh.read().split('\n')
    comprobar('tras «}»: la etiqueta va después de la llave',
              lineas[1] == '}(text-colour:purple)[Cheshire: ] —¡Espera! —Cheshire se detiene a unos pasos.'
              and lineas[2] == '}(if: _x)[(text-colour:purple)[Cheshire: ] —Hola.]', lineas[1:3])

print('\nTODO CORRECTO' if not fallos else f'\n{fallos} FALLO(S)')
sys.exit(1 if fallos else 0)
