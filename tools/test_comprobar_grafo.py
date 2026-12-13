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
    # T-005: parcial = capítulo a medio migrar. Un pasaje del diseño que aún falta (Fantasma) y su enlace no cuentan;
    # lo que sobra en el código sigue contando.
    fantasma = de_mas + '| Fantasma | A | — |\n'
    errs = [e for e in cg.comparar(fantasma, nav, aristas, parcial=True) if 'Mermaid' not in e]
    comprobar('parcial: no cuenta el pasaje que aún falta ni su enlace', errs == [], errs)
    comprobar('sin parcial, sí cuenta', any('Fantasma' in e for e in cg.comparar(fantasma, nav, aristas)))
    comprobar('parcial: lo que sobra en el código sí cuenta', any('código y no en el diseño: E' in e for e in cg.comparar(sin_pasaje, nav, aristas, parcial=True)))
    cond = texto.replace('| A | B | — |', '| A | B | si $llave es verdadera |')
    comprobar('la condición es texto libre', cg.comparar(cond, nav, aristas) == [])
    comprobar('sin tabla de transiciones', any('Transiciones' in e for e in cg.comparar('# nada', nav, aristas)))
    sin_mermaid = texto[:texto.index('## Grafo')] + texto[texto.index('## Transiciones'):]
    comprobar('el Mermaid es opcional', cg.comparar(sin_mermaid, nav, aristas) == [])

# --- 1 bis. Transiciones indirectas (T-059): tabla de datos con "pasaje" y temporal _destino ---------
TWEE_IND = """:: StoryData
{"ifid": "X", "start": "Hall"}

:: Hall
(display:"_frag/menu") [[Archivador]] [[Usa numeros]]

:: _frag/menu [biblioteca fragmento]
(display:"_datos/destinos")(for:each _d, ...$destinos)[(link:_d's texto)[(goto:_d's pasaje)]]

:: _datos/destinos [biblioteca datos]
(set:$destinos to (a:(dm:"texto", "Ir a los aseos", "pasaje", "Aseos"), (dm:"texto", "Al patio", "pasaje", "Patio")))

:: _datos/numeros [biblioteca datos]
(set:$numeros to (dm:"texto", "nada", "otro", "Aseos"))

:: Usa numeros
(display:"_datos/numeros")

:: Archivador
(set:_destino to "Expediente")(display:"_frag/abrir")

:: _frag/abrir [biblioteca fragmento]
(link:"Abrir")[(goto:_destino)]

:: Aseos
x

:: Patio
y

:: Expediente
z
"""
with tempfile.TemporaryDirectory() as d:
    open(os.path.join(d, 'a.twee'), 'w', encoding='utf-8').write(TWEE_IND)
    _, nav, aristas = cg.extraer(d)
    comprobar('T-059: el que muestra la tabla de datos enlaza con cada "pasaje"',
              {('_frag/menu', 'Aseos'), ('_frag/menu', 'Patio'), ('_frag/menu', '_datos/destinos')} <= aristas, aristas)
    comprobar('T-059: la tabla de datos no enlaza por sí misma', not any(de == '_datos/destinos' for de, _ in aristas), aristas)
    comprobar('T-059: una tabla sin clave "pasaje" no da enlaces',
              {a for de, a in aristas if de == 'Usa numeros'} == {'_datos/numeros'}, aristas)
    comprobar('T-059: (set:_destino to "X") enlaza con X', ('Archivador', 'Expediente') in aristas, aristas)
    comprobar('T-059: _frag/abrir no inventa destinos', not any(de == '_frag/abrir' for de, _ in aristas), aristas)

    # El lint: Expediente, Aseos y Patio alcanzables; un destino de tabla o un _destino inexistentes, rotos
    import contextlib
    import io
    import lint_twee as lt

    def lint(texto):
        open(os.path.join(d, 'a.twee'), 'w', encoding='utf-8').write(texto)
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            lt.main([d])
        t = salida.getvalue()
        seccion = lambda nombre: t.split(f'[{nombre}]')[1].split('\n[')[0]
        return seccion('Enlaces rotos'), seccion('Pasajes inalcanzables')

    rotos, inalcanzables = lint(TWEE_IND)
    comprobar('T-059 lint: sin enlaces rotos', not rotos.strip(), rotos)
    comprobar('T-059 lint: destinos indirectos alcanzables',
              not any(n in inalcanzables for n in ('Expediente', 'Aseos', 'Patio')), inalcanzables)
    rotos, _ = lint(TWEE_IND.replace('"pasaje", "Patio"', '"pasaje", "Patiio"')
                    .replace('_destino to "Expediente"', '_destino to "Expedient"'))
    comprobar('T-059 lint: destino de tabla roto', "'_frag/menu' -> 'Patiio'" in rotos, rotos)
    comprobar('T-059 lint: _destino roto', "'Archivador' -> 'Expedient'" in rotos, rotos)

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
