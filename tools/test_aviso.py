#!/usr/bin/env python3
"""Pruebas del aviso de contenido común (T-039, docs/JUEGO.md §6, shared/logic/aviso.twee).

Compila con Tweego shared/logic + tests/aviso/comun (un «Aviso de contenido» de relleno) + cada capítulo de prueba de
tests/aviso/, lo juega en Chromium y comprueba: que el capítulo empieza en el aviso, que «Continuar» lleva a su primera
pantalla (la de la etiqueta inicio-capitulo, se llame como se llame) y que, sin esa etiqueta, el error se ve en pantalla.
Si existe shared/aviso/ (el texto de verdad), comprueba además que define el pasaje «Aviso de contenido» y que termina
con el enlace común.

Uso: python3 tools/test_aviso.py     (código de salida 0 = todo bien)
"""
import os
import re
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ULTIMO = "[...document.querySelectorAll('tw-passage')].pop()"
fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    if not condicion:
        fallos += 1
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))


def compilar(tmp, capitulo, env):
    html = os.path.join(tmp, f'{capitulo}.html')
    r = subprocess.run(['tweego', '-o', html, os.path.join(RAIZ, 'shared', 'logic'),
                        os.path.join(RAIZ, 'tests', 'aviso', 'comun'), os.path.join(RAIZ, 'tests', 'aviso', capitulo)],
                       env=env, capture_output=True, text=True)
    comprobar(f'{capitulo}: Tweego compila', r.returncode == 0, r.stderr.strip())
    return html if r.returncode == 0 else None


def texto(pag):
    return pag.evaluate(f"() => {ULTIMO}.innerText")


def errores(pag):
    return pag.evaluate("() => [...document.querySelectorAll('tw-error')].map(e => e.innerText)")


def pulsar(pag, enlace):
    pag.evaluate(f"() => {ULTIMO}.dataset.visto = '1'")
    pag.locator('tw-passage').last.locator('tw-link', has_text=enlace).first.click()
    pag.wait_for_function("() => { const ps = document.querySelectorAll('tw-passage');"
                          " return ps.length === 1 && !ps[0].dataset.visto; }", timeout=5000)


def estatico():
    """Si ya hay texto de verdad en shared/aviso/, que respete el contrato."""
    carpeta = os.path.join(RAIZ, 'shared', 'aviso')
    if not os.path.isdir(carpeta):
        print('·     shared/aviso/ aún no existe (el texto llega con T-053): solo se prueba el mecanismo')
        return
    todo = ''.join(open(os.path.join(carpeta, f), encoding='utf-8').read()
                   for f in sorted(os.listdir(carpeta)) if f.endswith('.twee'))
    m = re.search(r'^:: Aviso de contenido\b[^\n]*\n(.*?)(?=^:: |\Z)', todo, re.M | re.S)
    comprobar('shared/aviso/ define el pasaje «Aviso de contenido»', m is not None)
    if m:
        comprobar('«Aviso de contenido» termina con (display:"_frag/aviso/continuar")',
                  m.group(1).rstrip().endswith('(display:"_frag/aviso/continuar")'), m.group(1)[-120:])


def main():
    from playwright.sync_api import sync_playwright
    estatico()
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        nav = pw.chromium.launch()
        try:
            for cap, primera in (('cap_a', 'PRIMERA-A'), ('cap_b', 'PRIMERA-B')):
                html = compilar(tmp, cap, env)
                if not html:
                    continue
                pag = nav.new_page()
                pag.goto('file://' + html)
                pag.wait_for_selector('tw-passage')
                comprobar(f'{cap}: empieza en el aviso', 'AVISO-RELLENO' in texto(pag), texto(pag))
                pulsar(pag, 'Continuar')
                comprobar(f'{cap}: «Continuar» lleva a la pantalla con inicio-capitulo', primera in texto(pag), texto(pag))
                comprobar(f'{cap}: sin errores de Harlowe', not errores(pag), errores(pag)[:3])
            html = compilar(tmp, 'sin_inicio', env)
            if html:
                pag = nav.new_page()
                pag.goto('file://' + html)
                pag.wait_for_selector('tw-passage')
                comprobar('sin etiqueta inicio-capitulo: el error de montaje se ve en pantalla',
                          'ERROR DE MONTAJE' in texto(pag) and 'Continuar' not in texto(pag), texto(pag))
        except Exception as e:
            comprobar('las partidas de prueba llegan al final', False, repr(e)[:300])
        nav.close()


if __name__ == '__main__':
    main()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
