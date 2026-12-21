#!/usr/bin/env python3
"""Pruebas de tools/preparar_implementacion.py (T-131). Uso: python3 tools/test_preparar_implementacion.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import preparar_implementacion as pi  # noqa: E402

fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


def ficha(estado='aprobada', enriquecida='Entra.'):
    return (f'---\nid: cap9/x\ncapitulo: 9\nestado: {estado}\naprobacion: 2026-12-13\n---\n'
            f'## Narración enriquecida\n{enriquecida}\n\n## AÑADIDOS\nNinguno\n')


CAMPO = 'Escribe.\n\n(input: bind $clave)\n(link: "Entregar")[(go-to: "Otra")]'

b, a, ad = pi.revisar_ficha(ficha(), set())
comprobar('ficha aprobada sin nada raro: limpia', not (b or a or ad), (b, a, ad))
b, _, _ = pi.revisar_ficha(ficha('enriquecida'), set())
comprobar('ficha sin aprobar: BLOQUEA', bool(b), b)
_, _, ad = pi.revisar_ficha(ficha(enriquecida=CAMPO), set())
comprobar('campo cuyo envío no está en entradas(): ADAPTAR', any('«Entregar»' in x for x in ad), ad)
_, _, ad = pi.revisar_ficha(ficha(enriquecida=CAMPO), {'Entregar'})
comprobar('campo con su envío en entradas(): limpio', not ad, ad)
CLAVE = ficha().replace('## Narración enriquecida', '## Hechos obligatorios\n- Etiquetas `pedir-codigo`.\n\n## Narración enriquecida')
_, _, ad = pi.revisar_ficha(CLAVE, set())
comprobar('pide la clave (pedir-codigo) sin «Entregar la clave» en entradas(): ADAPTAR', any('pedir-codigo' in x for x in ad), ad)
_, _, ad = pi.revisar_ficha(CLAVE, {'Entregar la clave'})
comprobar('pide la clave con «Entregar la clave» en entradas(): limpio', not ad, ad)
_, _, ad = pi.revisar_ficha(ficha(enriquecida='(input: bind $x)\n[[Seguir->Otra]]'), set())
comprobar('campo sin (link:) de envío: ADAPTAR', any('sin enlace de envío' in x for x in ad), ad)
_, _, ad = pi.revisar_ficha(ficha(enriquecida='Espera.\n(after: 2s)[Llega.]\n(click: ?a)[x]'), set())
comprobar('macros de tiempo y ratón: ADAPTAR', any('(after:)' in x for x in ad) and any('(click:)' in x for x in ad), ad)
_, _, ad = pi.revisar_ficha(ficha(enriquecida='(link-goto: "Ir", "Otra") (link: "Abrir")[x]'), set())
comprobar('enlaces normales no son ADAPTAR', not ad, ad)
_, a, _ = pi.revisar_ficha(ficha(enriquecida='**Bloque A**\nEntra.\n- Si tiene el cuchillo, lo saca.'), set())
comprobar('formas dudosas: AVISO', bool(a), a)

with tempfile.TemporaryDirectory() as d:
    os.makedirs(os.path.join(d, 'diseno', 'cap9', 'fichas'))
    with open(os.path.join(d, 'diseno', 'cap9', 'diseno.md'), 'w', encoding='utf-8') as fh:
        fh.write('## Pasajes\n\n| pasaje | tipo | ficha |\n|---|---|---|\n'
                 '| Uno | escena | diseno/cap9/fichas/uno.md |\n| Dos | escena | diseno/cap9/fichas/dos.md |\n')
    with open(os.path.join(d, 'diseno', 'cap9', 'fichas', 'uno.md'), 'w', encoding='utf-8') as fh:
        fh.write(ficha())
    filas, errores = pi.revisar(9, raiz=d, entradas=set())
    por_pasaje = {f[0]: f for f in filas}
    comprobar('diseño: lee la tabla «Pasajes»', set(por_pasaje) == {'Uno', 'Dos'} and not errores, (filas, errores))
    comprobar('diseño: pasaje sin ficha: BLOQUEA', bool(por_pasaje['Dos'][2]) and not por_pasaje['Uno'][2], filas)
    _, errores = pi.revisar(8, raiz=d, entradas=set())
    comprobar('sin diseno.md: error', bool(errores), errores)

filas, errores = pi.revisar(3)
comprobar('el cap. 3 real se puede implementar', not errores and not any(f[2] or f[4] for f in filas),
          [f for f in filas if f[2] or f[4]])
filas, errores = pi.revisar(4)
comprobar('el cap. 4 real no tiene ADAPTAR (T-187: entradas(4) con claves del cap. 3)', not errores and not any(f[4] for f in filas),
          [f for f in filas if f[4]])

print(f'\n{"TODO CORRECTO" if not fallos else str(fallos) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
