#!/usr/bin/env python3
"""Pruebas de tools/comprobar_grafo.py: caso sintético, capítulos 1 y 2 reales y diseños manipulados.

Uso: python3 tools/test_comprobar_grafo.py     (código de salida 0 = todo bien)
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_grafo as cg  # noqa: E402

fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


# --- 1. Capítulo sintético: todos los tipos de enlace ---------------------------
TWEE = """:: StoryTitle
Prueba

:: StoryData
{"ifid": "X", "start": "A"}

:: Config [startup]
(set: $x to 1)

:: A [escena-principal]
[[Ir a B|B]] y [[C]] y [[Volver->A]] (goto: "D") (link-goto: "texto", "E")

:: B
(display: "D")

:: C
Fin.

:: D
(goto: "Pág " + (str: $n))

:: E
Nada.

:: Pág 1
x

:: Pág 2
y
"""
with tempfile.TemporaryDirectory() as d:
    open(os.path.join(d, 'a.twee'), 'w', encoding='utf-8').write(TWEE)
    titulo, nav, aristas = cg.extraer(d)
    comprobar('título leído', titulo == 'Prueba', titulo)
    comprobar('startup y especiales no son pasajes', set(nav) == {'A', 'B', 'C', 'D', 'E', 'Pág 1', 'Pág 2'}, set(nav))
    esperadas = {('A', 'B'), ('A', 'C'), ('A', 'A'), ('A', 'D'), ('A', 'E'), ('B', 'D'),
                 ('D', 'Pág 1'), ('D', 'Pág 2')}
    comprobar('enlaces: [[ ]], ->, goto, link-goto, display y dinámico con prefijo', aristas == esperadas, aristas ^ esperadas)
    texto = cg.generar(9, titulo, nav, aristas)
    comprobar('lo generado coincide con el código', cg.comparar(texto, nav, aristas) == [], cg.comparar(texto, nav, aristas))

    # Diseños manipulados
    quitada = texto.replace('| A | E | — |\n', '')
    comprobar('falta una transición en la tabla', any('A -> E' in e for e in cg.comparar(quitada, nav, aristas)))
    sobra = texto + '| C | A | — |\n'
    errs = cg.comparar(sobra, nav, aristas)
    comprobar('sobra una transición en la tabla', any('diseño y no en el código: C -> A' in e for e in errs), errs)
    sin_pasaje = texto.replace('| E | escena | — |\n', '')
    comprobar('falta un pasaje en el diseño', any('código y no en el diseño: E' in e for e in cg.comparar(sin_pasaje, nav, aristas)))
    de_mas = texto.replace('| E | escena | — |\n', '| E | escena | — |\n| Fantasma | escena | — |\n')
    comprobar('pasaje inventado en el diseño', any('Fantasma' in e for e in cg.comparar(de_mas, nav, aristas)))
    dibujo = texto.replace('  p1 --> p2\n', '', 1)
    errs = cg.comparar(dibujo, nav, aristas)
    comprobar('el dibujo Mermaid no miente (arista quitada)', any('Mermaid' in e for e in errs), errs)
    cond = texto.replace('| A | B | — |', '| A | B | si $llave es verdadera |')
    comprobar('la condición es texto libre', cg.comparar(cond, nav, aristas) == [])
    comprobar('sin tabla de transiciones', any('Transiciones' in e for e in cg.comparar('# nada', nav, aristas)))
    sin_mermaid = texto[:texto.index('## Grafo')] + texto[texto.index('## Transiciones'):]
    comprobar('el Mermaid es opcional', cg.comparar(sin_mermaid, nav, aristas) == [])

# --- 2. Capítulos reales 1 y 2: generar -> comprobar, y manipulaciones -----------------
for n in (1, 2):
    titulo, nav, aristas = cg.extraer(cg.carpeta_fuente(n))
    texto = cg.generar(n, titulo, nav, aristas)
    comprobar(f'cap {n}: el diseño generado coincide ({len(nav)} pasajes, {len(aristas)} transiciones)',
              cg.comparar(texto, nav, aristas) == [])
    primera = next(l for l in texto.splitlines() if l.startswith('| ') and ' | ' in l and l.count('|') == 4
                   and l.split('|')[1].strip() not in ('pasaje', 'de'))
    comprobar(f'cap {n}: detecta una fila alterada', cg.comparar(texto.replace(primera + '\n', '', 1), nav, aristas) != [])

# --- 3. Si existen los diseños guardados en el repo, deben coincidir con el código ------
for n in (1, 2):
    ruta = cg.ruta_diseno(n)
    if os.path.exists(ruta):
        titulo, nav, aristas = cg.extraer(cg.carpeta_fuente(n))
        errs = cg.comparar(open(ruta, encoding='utf-8').read(), nav, aristas)
        comprobar(f'diseno/cap{n}/diseno.md del repo coincide con el código', errs == [], errs[:3])

print(f'\n{"TODO CORRECTO" if not fallos else str(fallos) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
