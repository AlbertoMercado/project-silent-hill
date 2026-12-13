#!/usr/bin/env python3
"""Pruebas del lector común de la Verdad (T-043, docs/VERDAD.md, shared/logic/verdad.twee).

Compila con Tweego shared/logic + tests/verdad/ (arnés y fragmentos de prueba), lo juega en Chromium (Playwright)
pulsando enlaces y comprueba: el siguiente fragmento sin leer, la paginación, «completo» = llegar a la última página
en una misma lectura (V-2), que leer a medias no cuenta, que la Verdad suma una sola vez por lectura, la reacción
del fragmento (con la temporal _brazos que le pasa el cierre, T-069) y qué pasa cuando no queda fragmento.

Uso: python3 tools/test_verdad.py     (código de salida 0 = todo bien)
"""
import os
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    if not condicion:
        fallos += 1
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))


ULTIMO = "[...document.querySelectorAll('tw-passage')].pop()"   # en la transición conviven dos tw-passage


class Partida:
    def __init__(self, pag):
        self.pag = pag

    def texto(self):
        return self.pag.evaluate(f"() => {ULTIMO}.innerText")

    def enlaces(self):
        return self.pag.evaluate(f"() => [...{ULTIMO}.querySelectorAll('tw-link')].map(x => x.innerText)")

    def errores(self):
        return self.pag.evaluate("() => [...document.querySelectorAll('tw-error')].map(e => e.innerText)")

    def pulsar(self, texto):
        """Pulsa el enlace y espera a que otro tw-passage sustituya al actual: (link:) se reemplaza por su
        contenido antes del (goto:), así que esperar a que cambie el texto no basta."""
        self.pag.evaluate(f"() => {ULTIMO}.dataset.visto = '1'")
        self.pag.locator('tw-passage').last.locator('tw-link', has_text=texto).first.click()
        self.pag.wait_for_function("() => { const ps = document.querySelectorAll('tw-passage');"
                                   " return ps.length === 1 && !ps[0].dataset.visto; }", timeout=5000)

    def estado(self):
        linea = next((l for l in self.texto().splitlines() if l.startswith('#ESTADO;')), '')
        return linea.split(';')[1:]


def jugar(p):
    comprobar('soporte: hay fragmento 1 y se ofrece abrirlo', 'Abrir' in p.enlaces(), p.enlaces())
    p.pulsar('Abrir')
    comprobar('abre el fragmento 1 en la página 1', 'F1P1' in p.texto(), p.texto())
    comprobar('página 1: sin «Anterior», con «Siguiente»', p.enlaces() == ['Siguiente →', 'Cerrar'], p.enlaces())
    p.pulsar('Siguiente')
    comprobar('página 2', 'F1P2' in p.texto() and p.enlaces() == ['← Anterior', 'Siguiente →', 'Cerrar'], p.enlaces())
    p.pulsar('Cerrar')
    comprobar('leer a medias: no suma Verdad ni es completo', p.estado() == ['-', 'false'], p.estado())
    comprobar('leer a medias: sin reacción', 'REACCION-1' not in p.texto())
    p.pulsar('Volver')
    p.pulsar('Abrir')
    comprobar('al volver a abrir empieza en la página 1 (V-2)', 'F1P1' in p.texto(), p.texto())
    p.pulsar('Siguiente')
    p.pulsar('Siguiente')
    comprobar('última página: sin «Siguiente»', 'F1P3' in p.texto() and p.enlaces() == ['← Anterior', 'Cerrar'],
              p.enlaces())
    p.pulsar('Anterior')
    comprobar('retroceder desde la última página', 'F1P2' in p.texto(), p.texto())
    p.pulsar('Cerrar')
    comprobar('completo aunque se retroceda: Verdad 1', p.estado() == ['1', 'true'], p.estado())
    comprobar('reacción del fragmento 1', 'REACCION-1' in p.texto(), p.texto())
    comprobar('la reacción lee la temporal del cierre: _brazos «marcados» (T-069)', 'REACCION-1;marcados' in p.texto(),
              p.texto())
    p.pulsar('Recargar')
    comprobar('volver a mostrar el cierre no suma otra vez', p.estado() == ['1', 'true'], p.estado())
    p.pulsar('Recargar limpios')
    comprobar('la reacción lee la temporal del cierre: _brazos «limpios» (T-069)', 'REACCION-1;limpios' in p.texto(),
              p.texto())
    comprobar('cambiar _brazos tampoco suma otra vez', p.estado() == ['1', 'true'], p.estado())
    p.pulsar('Volver')
    p.pulsar('Abrir')
    comprobar('siguiente fragmento sin leer: el 2', 'F2P1' in p.texto(), p.texto())
    comprobar('fragmento de una página: sin navegación', p.enlaces() == ['Cerrar'], p.enlaces())
    p.pulsar('Cerrar')
    comprobar('una sola página ya es completa: Verdad 2', p.estado() == ['2', 'true'], p.estado())
    comprobar('fragmento sin reacción: no se muestra ninguna', 'REACCION' not in p.texto(), p.texto())
    p.pulsar('Volver')
    comprobar('sin fragmento siguiente: no se ofrece abrir y se pinta _sin_fragmento',
              'Abrir' not in p.enlaces() and 'SIN-FRAGMENTO' in p.texto(), (p.enlaces(), p.texto()))
    comprobar('sin errores de Harlowe', not p.errores(), p.errores()[:3])


def main():
    from playwright.sync_api import sync_playwright
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        html = os.path.join(tmp, 'verdad.html')
        r = subprocess.run(['tweego', '-o', html, os.path.join(RAIZ, 'shared', 'logic'),
                            os.path.join(RAIZ, 'tests', 'verdad')], env=env, capture_output=True, text=True)
        comprobar('Tweego compila el arnés', r.returncode == 0, r.stderr.strip())
        if r.returncode:
            return
        nav = pw.chromium.launch()
        pag = nav.new_page()
        pag.goto('file://' + html)
        pag.wait_for_selector('tw-passage')
        try:
            jugar(Partida(pag))
        except Exception as e:  # un enlace que no aparece, por ejemplo
            comprobar('la partida de prueba llega al final', False, repr(e)[:300])
        nav.close()


if __name__ == '__main__':
    main()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
