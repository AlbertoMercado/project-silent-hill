#!/usr/bin/env python3
"""Pruebas del aviso de contenido común (T-039, docs/JUEGO.md §6, shared/logic/aviso.twee).

Compila con Tweego shared/logic + tests/aviso/comun (un «Aviso de contenido» de relleno) + cada capítulo de prueba de
tests/aviso/, lo juega en Chromium y comprueba: que el capítulo empieza en el aviso, que «Continuar» lleva a su primera
pantalla (la de la etiqueta inicio-capitulo, se llame como se llame) y que, sin esa etiqueta, el error se ve en pantalla.
T-074: que «Continuar» a secas no guarda nada y que «Continuar y no volver a mostrar este aviso» hace que, en el mismo
navegador, el otro capítulo, una carga nueva y un (restart:) empiecen ya en la primera pantalla; sin inicio-capitulo, el
error de montaje se sigue viendo.
T-212: quien ocultó una versión anterior del aviso lo vuelve a ver, y al ocultarlo de nuevo ya no sale.
Si existe shared/aviso/ (el texto de verdad), comprueba además que define el pasaje «Aviso de contenido», con las etiquetas
no-hud y escena-sin-titulo (T-073), y que termina con el enlace común.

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
ETIQUETAS_AVISO = {'no-hud', 'escena-sin-titulo'}   # docs/JUEGO.md §6 (T-052, T-073)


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
    m = re.search(r'^:: Aviso de contenido\b([^\n]*)\n(.*?)(?=^:: |\Z)', todo, re.M | re.S)
    comprobar('shared/aviso/ define el pasaje «Aviso de contenido»', m is not None)
    if m:
        cabecera = re.search(r'\[([^\]]*)\]', m.group(1))
        etiquetas = set(cabecera.group(1).split()) if cabecera else set()
        comprobar('«Aviso de contenido» lleva las etiquetas no-hud y escena-sin-titulo (T-073)',
                  ETIQUETAS_AVISO <= etiquetas, sorted(etiquetas))
        comprobar('«Aviso de contenido» termina con (display:"_frag/aviso/continuar")',
                  m.group(2).rstrip().endswith('(display:"_frag/aviso/continuar")'), m.group(2)[-120:])


CLAVE = 'project-silent-hill/aviso-oculto'   # la de «Aviso de contenido JS» (shared/logic/aviso.twee)


def version_aviso():
    """VERSION del texto del aviso (T-212), leída del script para no repetirla aquí."""
    with open(os.path.join(RAIZ, 'shared', 'logic', 'aviso.twee'), encoding='utf-8') as f:
        return int(re.search(r'var VERSION = (\d+);', f.read()).group(1))


def abrir(ctx, html):
    pag = ctx.new_page()
    pag.goto('file://' + html)
    pag.wait_for_selector('tw-passage')
    pag.wait_for_timeout(300)   # deja que el script salte el aviso si toca
    return pag


def guardado(pag):
    return pag.evaluate(f"() => localStorage.getItem('{CLAVE}')")


def main():
    from playwright.sync_api import sync_playwright
    estatico()
    version = version_aviso()
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        nav = pw.chromium.launch()
        try:
            htmls = {c: compilar(tmp, c, env) for c in ('cap_a', 'cap_b', 'sin_inicio')}
            # Sin preferencia guardada: el aviso sale siempre (cada capítulo en un navegador limpio).
            for cap, primera in (('cap_a', 'PRIMERA-A'), ('cap_b', 'PRIMERA-B')):
                if not htmls[cap]:
                    continue
                pag = abrir(nav.new_context(), htmls[cap])
                comprobar(f'{cap}: empieza en el aviso', 'AVISO-RELLENO' in texto(pag), texto(pag))
                comprobar(f'{cap}: el aviso ofrece no volver a mostrarlo (T-074)',
                          'no volver a mostrar' in texto(pag), texto(pag))
                etiquetas = set((pag.evaluate(f"() => {ULTIMO}.getAttribute('tags')") or '').split())
                comprobar(f'{cap}: el aviso lleva no-hud y escena-sin-titulo (T-073)', ETIQUETAS_AVISO <= etiquetas,
                          sorted(etiquetas))
                pulsar(pag, 'Continuar')
                comprobar(f'{cap}: «Continuar» lleva a la pantalla con inicio-capitulo', primera in texto(pag), texto(pag))
                comprobar(f'{cap}: «Continuar» a secas no guarda la preferencia (T-074)', guardado(pag) is None,
                          guardado(pag))
                comprobar(f'{cap}: sin errores de Harlowe', not errores(pag), errores(pag)[:3])
                pag.context.close()
            if htmls['sin_inicio']:
                pag = abrir(nav.new_context(), htmls['sin_inicio'])
                comprobar('sin etiqueta inicio-capitulo: el error de montaje se ve en pantalla',
                          'ERROR DE MONTAJE' in texto(pag) and 'Continuar' not in texto(pag), texto(pag))
                pag.context.close()
            # T-074: con «no volver a mostrar», el mismo navegador ya no lo enseña.
            if htmls['cap_a'] and htmls['cap_b'] and htmls['sin_inicio']:
                ctx = nav.new_context()
                pag = abrir(ctx, htmls['cap_a'])
                pulsar(pag, 'no volver a mostrar')
                comprobar('T-074: «no volver a mostrar» lleva a la pantalla con inicio-capitulo', 'PRIMERA-A' in texto(pag),
                          texto(pag))
                comprobar('T-074: «no volver a mostrar» guarda la preferencia', guardado(pag) == str(version),
                          guardado(pag))
                pag.close()
                for cap, primera, que in (('cap_b', 'PRIMERA-B', 'el otro capítulo'),
                                          ('cap_a', 'PRIMERA-A', 'una carga nueva del mismo capítulo')):
                    pag = abrir(ctx, htmls[cap])
                    comprobar(f'T-074: {que} empieza en su primera pantalla, sin el aviso',
                              primera in texto(pag) and 'AVISO-RELLENO' not in texto(pag), texto(pag))
                    comprobar(f'T-074: {que}, sin errores de Harlowe', not errores(pag), errores(pag)[:3])
                    visibles = pag.evaluate("() => [...document.querySelectorAll('tw-passage')]"
                                            ".filter(p => getComputedStyle(p).visibility !== 'visible').length")
                    comprobar(f'T-074: {que}, la pantalla se ve (el aviso ya no la oculta)', visibles == 0, visibles)
                pag.locator('tw-link', has_text='Reiniciar').first.click()
                pag.wait_for_load_state()
                pag.wait_for_selector('tw-passage')
                pag.wait_for_timeout(300)
                comprobar('T-074: tras (restart:) empieza en la primera pantalla, sin el aviso',
                          'PRIMERA-A' in texto(pag) and 'AVISO-RELLENO' not in texto(pag), texto(pag))
                pag = abrir(ctx, htmls['sin_inicio'])
                comprobar('T-074: con la preferencia, sin inicio-capitulo el error de montaje se sigue viendo',
                          'ERROR DE MONTAJE' in texto(pag), texto(pag))
                ctx.close()
                # T-212: la preferencia de un texto anterior (o un valor que no es un número) no oculta el nuevo.
                for viejo in (str(version - 1), 'x'):
                    ctx = nav.new_context()
                    pag = abrir(ctx, htmls['cap_a'])
                    pag.evaluate(f"() => localStorage.setItem('{CLAVE}', '{viejo}')")
                    pag.close()
                    pag = abrir(ctx, htmls['cap_b'])
                    comprobar(f'T-212: con la preferencia antigua «{viejo}», el aviso vuelve a salir',
                              'AVISO-RELLENO' in texto(pag), texto(pag))
                    pulsar(pag, 'no volver a mostrar')
                    pag.close()
                    pag = abrir(ctx, htmls['cap_a'])
                    comprobar(f'T-212: tras ocultarlo de nuevo (antes «{viejo}»), ya no sale',
                              'PRIMERA-A' in texto(pag) and 'AVISO-RELLENO' not in texto(pag), texto(pag))
                    ctx.close()
        except Exception as e:
            comprobar('las partidas de prueba llegan al final', False, repr(e)[:300])
        nav.close()


if __name__ == '__main__':
    main()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
