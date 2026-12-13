#!/usr/bin/env python3
"""Pruebas de tools/comprobar_ficha.py: fichas válidas y fichas que deben fallar.

Uso: python3 tools/test_comprobar_ficha.py     (código de salida 0 = todo bien)
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_ficha as cf  # noqa: E402

PJ, LG = {'samantha', 'marta'}, {'hab207'}


def ficha(estado='esqueleto', aprobacion='', pasaje='Prueba', objetivo='Sam entra.', hechos='- Abre la puerta.',
          narracion='', enriquecida='', anadidos=None, dudas=None, personajes='[samantha]'):
    s = f"""---
id: cap9/prueba
capitulo: 9
estado: {estado}
pasaje: {pasaje}
aprobacion: {aprobacion}
tipo: escena
personajes: {personajes}
lugares: [hab207]
lee_estado: []
escribe_estado: []
salidas: [cap9/otra]
longitud: corta
---
## Objetivo narrativo
{objetivo}

## Hechos obligatorios
{hechos}

## Narración
{narracion}

## Narración enriquecida
{enriquecida}
"""
    if anadidos is not None:
        s += f'\n## AÑADIDOS\n{anadidos}\n'
    if dudas is not None:
        s += f'\n## DUDAS\n{dudas}\n'
    return s


COMPLETA = dict(narracion='Texto del autor.', enriquecida='Texto enriquecido.', anadidos='Ninguno', dudas='Ninguna')

# (nombre, texto de la ficha, ¿debe pasar?, fragmento esperado del error)
CASOS = [
    ('esqueleto válido', ficha(), True, ''),
    ('esqueleto sin hechos', ficha(hechos='-'), False, 'hechos obligatorios'),
    ('esqueleto sin objetivo', ficha(objetivo=''), False, 'objetivo narrativo'),
    ('preparada con narración', ficha('preparada', narracion='Texto del autor.'), True, ''),
    ('preparada SIN narración', ficha('preparada'), False, 'narracion'),
    ('preparada con narración solo en comentario', ficha('preparada', narracion='<!-- pendiente -->'), False, 'narracion'),
    ('enriquecida completa', ficha('enriquecida', **COMPLETA), True, ''),
    ('enriquecida sin enriquecer', ficha('enriquecida', narracion='x', anadidos='Ninguno', dudas='Ninguna'), False, 'enriquecida'),
    ('enriquecida sin AÑADIDOS', ficha('enriquecida', narracion='x', enriquecida='y', dudas='Ninguna'), False, 'AÑADIDOS'),
    ('enriquecida sin DUDAS', ficha('enriquecida', narracion='x', enriquecida='y', anadidos='Ninguno'), False, 'DUDAS'),
    ('aprobada con fecha', ficha('aprobada', aprobacion='2026-11-02', **COMPLETA), True, ''),
    ('aprobada SIN aprobación del autor', ficha('aprobada', **COMPLETA), False, 'aprobacion'),
    ('implementada sin aprobación', ficha('implementada', **COMPLETA), False, 'aprobacion'),
    ('implementada sin narración enriquecida',
     ficha('implementada', aprobacion='2026-11-02', narracion='x', anadidos='Ninguno', dudas='Ninguna'), False, 'enriquecida'),
    ('implementada sin nombre de pasaje', ficha('implementada', aprobacion='2026-11-02', pasaje='', **COMPLETA), False, 'pasaje'),
    ('verificada completa', ficha('verificada', aprobacion='2026-11-02', **COMPLETA), True, ''),
    ('estado inventado', ficha('hecha'), False, 'no válido'),
    ('personaje inexistente', ficha(personajes='[samantha, fantasma]'), False, 'fantasma'),
    ('sin cabecera', '## Objetivo narrativo\nhola', False, 'cabecera'),
]


def main():
    fallos = 0
    for nombre, texto, debe_pasar, fragmento in CASOS:
        errores = cf.comprobar(texto, PJ, LG)
        bien = (not errores) if debe_pasar else (bool(errores) and any(fragmento.lower() in e.lower() for e in errores))
        print(('ok    ' if bien else 'FALLA ') + nombre + ('' if bien else f'  -> {errores}'))
        fallos += 0 if bien else 1
    # Al recorrer una carpeta, diseno.md y esquema-autor.md no son fichas (T-021)
    with tempfile.TemporaryDirectory() as d:
        for nombre in ('diseno.md', 'esquema-autor.md', 'hall.md', '_notas.md'):
            open(os.path.join(d, nombre), 'w').write('sin cabecera\n')
        os.makedirs(os.path.join(d, 'arte', 'personajes'))
        open(os.path.join(d, 'arte', 'personajes', 'samantha.md'), 'w').write('sin cabecera\n')
        recogidas = sorted(os.path.basename(f) for f in cf.recoger([d], False))
        bien = recogidas == ['hall.md']
        print(('ok    ' if bien else 'FALLA ') + 'carpeta: se saltan diseno.md, esquema-autor.md, _* y arte/' + ('' if bien else f'  -> {recogidas}'))
        fallos += 0 if bien else 1
    fallos += 0 if test_avisos_de_forma() else 1
    print(f'\n{len(CASOS) + 2 - fallos}/{len(CASOS) + 2} casos correctos')
    return 1 if fallos else 0


def test_avisos_de_forma():
    """T-130: avisos de formato desde `enriquecida`; antes, nada."""
    mala = '**Bloque A**\nEntra.\n- Si tiene el cuchillo, lo saca.'
    ok = bool(cf.avisos_de_forma(ficha('enriquecida', narracion='x', enriquecida=mala, anadidos='Ninguno', dudas='Ninguna')))
    ok &= not cf.avisos_de_forma(ficha('preparada', narracion='x', enriquecida=mala))
    ok &= not cf.avisos_de_forma(ficha('enriquecida', narracion='x', enriquecida='Entra.\n\n—Hola.',
                                       anadidos='Ninguno', dudas='Ninguna'))
    print(('ok    ' if ok else 'FALLA ') + 'avisos de forma solo desde enriquecida y solo si hay formas dudosas')
    return ok


if __name__ == '__main__':
    sys.exit(main())
