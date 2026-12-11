#!/usr/bin/env python3
"""Pruebas de las piezas comunes de juego desde el cap. 3 (T-022, docs/JUEGO.md, shared/juego/).

Compila con Tweego shared/juego + tests/juego/ (arnés con un Game Over de prueba), lo juega en Chromium y comprueba:
el HUD con los cuatro niveles de cordura (nombre y color, M-05) y el inventario (M-12), que nunca enseña la afinidad
(M-08), que respeta la etiqueta no-hud, que la cordura se acota de 0 a 4, que con cordura 0 el pasaje se ve entero
pero cualquier enlace lleva a Game Over (D-05) sin ejecutar lo que hacía el enlace, también cuando la cordura baja a 0
dentro del mismo pasaje sin cambiar de pasaje (T-086), que «volver a empezar» reinicia y que _frag/afinidad/cambiar
acota la afinidad de 0 a 100 (M-08, T-057) sin enseñarla en el HUD (D-27).

Uso: python3 tools/test_juego.py     (código de salida 0 = todo bien)
"""
import os
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ULTIMO = "[...document.querySelectorAll('tw-passage')].pop()"   # en la transición conviven dos tw-passage
fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    if not condicion:
        fallos += 1
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))


class Partida:
    def __init__(self, pag):
        self.pag = pag

    def texto(self):
        return self.pag.evaluate(f"() => {ULTIMO}.innerText")

    def hud(self):
        """(texto del HUD, color del nivel) o (None, None) si no hay HUD."""
        return tuple(self.pag.evaluate(f"""() => {{ const h = {ULTIMO}.querySelector('#hud');
            if (!h) return [null, null];
            const c = [...h.querySelectorAll('*')].filter(e => !e.children.length &&
                /Tranquila|Incómoda|Nerviosa|Pánico/.test(e.innerText)).pop();
            return [h.innerText.replace(/\\s+/g, ' ').trim(), c ? getComputedStyle(c).color : ''];
        }}"""))

    def cordura(self):
        linea = next((l for l in self.texto().splitlines() if l.startswith('#CORDURA;')), '')
        return linea.split(';')[1] if linea else None

    def errores(self):
        return self.pag.evaluate("() => [...document.querySelectorAll('tw-error')].map(e => e.innerText)")

    def pulsar(self, texto):
        """Pulsa el enlace y espera a que otro tw-passage sustituya al actual."""
        self.pag.evaluate(f"() => {ULTIMO}.dataset.visto = '1'")
        self.pag.locator('tw-passage').last.locator('tw-link', has_text=texto).first.click()
        self.pag.wait_for_function("() => { const ps = document.querySelectorAll('tw-passage');"
                                   " return ps.length === 1 && !ps[0].dataset.visto; }", timeout=5000)


COLORES = {'green': 'rgb(0, 128, 0)', 'yellow': 'rgb(255, 255, 0)', 'orange': 'rgb(255, 165, 0)', 'red': 'rgb(255, 0, 0)'}


def jugar(p):
    texto, color = p.hud()
    comprobar('HUD: cordura 4 = Tranquila, en verde', texto and 'Cordura: Tranquila' in texto and color == COLORES['green'],
              (texto, color))
    comprobar('HUD: inventario', texto and 'Cuchillo' in texto and 'Dibujo' in texto, texto)
    comprobar('HUD: no enseña la afinidad (M-08)', texto and 'finidad' not in texto and '63' not in texto, texto)
    p.pulsar('Subir')
    comprobar('la cordura no pasa de 4', p.cordura() == '4', p.cordura())
    for valor, nombre, col in (('3', 'Incómoda', 'yellow'), ('2', 'Nerviosa', 'orange'), ('1', 'Pánico', 'red')):
        p.pulsar('Bajar')
        texto, color = p.hud()
        comprobar(f'HUD: cordura {valor} = {nombre}, en {col}',
                  p.cordura() == valor and f'Cordura: {nombre}' in (texto or '') and color == COLORES[col], (p.cordura(), texto, color))
    p.pulsar('Sin HUD')
    comprobar('etiqueta no-hud: sin HUD', p.hud()[0] is None and 'SIN-HUD' in p.texto(), p.hud())
    p.pulsar('Volver')
    comprobar('con cordura 1 los enlaces van a su destino', 'INICIO-TEXTO-COMPLETO' in p.texto())
    p.pulsar('Bajar')
    texto, _ = p.hud()
    comprobar('cordura 0: el pasaje se ve entero (D-05)', p.cordura() == '0' and 'INICIO-TEXTO-COMPLETO' in p.texto(),
              p.texto())
    comprobar('cordura 0: el HUD no enseña nivel (el 0 no tiene nombre)', texto is not None and 'Cordura' not in texto, texto)
    p.pulsar('Subir')
    comprobar('cordura 0: un (link:) lleva a Game Over', 'GAME-OVER-PRUEBA' in p.texto(), p.texto())
    comprobar('Game Over: sin HUD (no-hud)', p.hud()[0] is None)
    etiquetas = p.pag.evaluate(f"() => {ULTIMO}.getAttribute('tags')") or ''
    comprobar('Game Over: etiqueta escena-sin-titulo, para el formato de .titulo (T-071)',
              'escena-sin-titulo' in etiquetas.split(), etiquetas)
    comprobar('sin errores de Harlowe antes de reiniciar', not p.errores(), p.errores()[:3])
    p.pulsar('Volver a empezar')
    comprobar('«Volver a empezar el capítulo» reinicia: primera pantalla con el estado inicial',
              'INICIO-TEXTO-COMPLETO' in p.texto() and p.cordura() == '4', (p.cordura(), p.texto()[:80]))


def desvio_por_tipo(pag_nueva, enlace):
    """Lleva la cordura a 0 y pulsa un enlace de otro tipo ([[ ]] o (link-goto:)): debe ir a Game Over."""
    p = Partida(pag_nueva)
    for _ in range(4):
        p.pulsar('Bajar')
    p.pulsar(enlace)
    comprobar(f'cordura 0: «{enlace}» lleva a Game Over', 'GAME-OVER-PRUEBA' in p.texto(), p.texto())


def desvio_mismo_pasaje(pag_nueva, enlace):
    """T-086: un (link:) baja la cordura a 0 sin cambiar de pasaje; el siguiente clic, de cualquier tipo, va a Game Over."""
    p = Partida(pag_nueva)
    p.pag.locator('tw-passage').last.locator('tw-link', has_text='Hundir aquí').first.click()
    p.pag.wait_for_function(f"() => {ULTIMO}.innerText.includes('HUNDIDA')", timeout=5000)
    comprobar('T-086: la cordura baja a 0 sin salir del pasaje, que se sigue viendo entero',
              'INICIO-TEXTO-COMPLETO' in p.texto() and p.pag.locator('.desvio-game-over tw-link').count() == 1, p.texto())
    p.pulsar(enlace)
    comprobar(f'T-086: en el mismo pasaje, «{enlace}» lleva a Game Over', 'GAME-OVER-PRUEBA' in p.texto(), p.texto())


# T-057: los mismos casos (afinidad de partida, delta) que el pasaje «Afinidad» del arnés.
CASOS_AFINIDAD = [(50, 5), (50, -10), (63, 10), (0, 0), (100, 0), (0, 5), (100, -5),
                  (0, -5), (3, -5), (5, -10), (100, 10), (95, 10), (98, 5)]


def afinidad(pag_nueva):
    """T-057: _frag/afinidad/cambiar suma _delta y acota de 0 a 100; la afinidad sigue sin salir en el HUD."""
    p = Partida(pag_nueva)
    p.pulsar('Afinidad')
    p.pag.locator('tw-passage').last.locator('tw-link', has_text='Probar afinidad').first.click()
    p.pag.wait_for_function(f"() => {ULTIMO}.innerText.includes('PROBADA')", timeout=5000)
    obtenidos = [tuple(int(x) for x in l.split(';')[1:4]) for l in p.texto().splitlines() if l.startswith('#AFINIDAD;')]
    comprobar('afinidad: salen todos los casos', len(obtenidos) == len(CASOS_AFINIDAD), obtenidos)
    for (inicio, delta), obtenido in zip(CASOS_AFINIDAD, obtenidos):
        esperado = (inicio, delta, min(100, max(0, inicio + delta)))
        comprobar(f'afinidad: {inicio} {delta:+d} = {esperado[2]}', obtenido == esperado, obtenido)
    texto, _ = p.hud()
    comprobar('afinidad: el HUD sigue sin enseñarla (D-27)', texto and 'finidad' not in texto and 'Cordura: Tranquila' in texto, texto)
    comprobar('afinidad: sin errores de Harlowe', not p.errores(), p.errores()[:3])


def main():
    from playwright.sync_api import sync_playwright
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        html = os.path.join(tmp, 'juego.html')
        r = subprocess.run(['tweego', '-o', html, os.path.join(RAIZ, 'shared', 'juego'),
                            os.path.join(RAIZ, 'tests', 'juego')], env=env, capture_output=True, text=True)
        comprobar('Tweego compila el arnés', r.returncode == 0, r.stderr.strip())
        if r.returncode:
            return
        nav = pw.chromium.launch()
        try:
            pag = nav.new_page()
            pag.goto('file://' + html)
            pag.wait_for_selector('tw-passage')
            jugar(Partida(pag))
            for enlace in ('Sin HUD', 'Otra'):
                pag = nav.new_page()
                pag.goto('file://' + html)
                pag.wait_for_selector('tw-passage')
                desvio_por_tipo(pag, enlace)
            for enlace in ('Subir', 'Sin HUD', 'Otra'):
                pag = nav.new_page()
                pag.goto('file://' + html)
                pag.wait_for_selector('tw-passage')
                desvio_mismo_pasaje(pag, enlace)
            pag = nav.new_page()
            pag.goto('file://' + html)
            pag.wait_for_selector('tw-passage')
            afinidad(pag)
        except Exception as e:  # un enlace que no aparece, por ejemplo
            comprobar('la partida de prueba llega al final', False, repr(e)[:300])
        nav.close()


if __name__ == '__main__':
    main()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
