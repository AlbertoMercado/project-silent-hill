#!/usr/bin/env python3
"""Pruebas de la reacción de Cheshire al código de entrada (T-044, opción C; shared/juego/codigo_reaccion.twee).

Compila con Tweego shared/logic + shared/juego + tests/codigo_reaccion/ (arnés y reacciones de prueba), lo juega en
Chromium y comprueba: la reacción común de cada resultado (vacio, erroneo, sobrante, incompleto, valido y UNKNOWN =
«desconocido»), que conserva sus saltos de línea, que el nivel sube con los intentos, el añadido opcional del capítulo,
que con un código no válido solo se puede reintentar (vuelve a pedir-codigo), que con uno válido «Comenzar capítulo N»
aplica el código y va a primera-escena, que el pasaje lleva no-hud y escena-sin-titulo (formato de escena, T-136),
que no quedan líneas en blanco antes de la salida (T-120), y que si falta una
reacción común el error se ve en pantalla.
T-077: si shared/comun/ (el texto de verdad, T-055) define alguna _frag/codigo/reaccion/<r>, comprueba que están todas
las que puede producir un capítulo: vacio, sobrante, erroneo, valido y desconocido; incompleto solo si hay un
«Capitulo N/fuente» con N >= 4 (en el cap. 3 el código tiene un eslabón y no puede quedarse corto sin estar vacío).

Uso: python3 tools/test_codigo_reaccion.py     (código de salida 0 = todo bien)
"""
import glob
import os
import re
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARNES = os.path.join(RAIZ, 'tests', 'codigo_reaccion')
ULTIMO = "[...document.querySelectorAll('tw-passage')].pop()"
fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    if not condicion:
        fallos += 1
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))


class Partida:
    def __init__(self, nav, html):
        self.pag = nav.new_page()
        self.pag.goto('file://' + html)
        self.pag.wait_for_selector('tw-passage')

    def texto(self):
        return self.pag.evaluate(f"() => {ULTIMO}.innerText")

    def enlaces(self):
        return self.pag.evaluate(f"() => [...{ULTIMO}.querySelectorAll('tw-link')].map(x => x.innerText)")

    def errores(self):
        return self.pag.evaluate("() => [...document.querySelectorAll('tw-error')].map(e => e.innerText)")

    def pulsar(self, texto):
        self.pag.evaluate(f"() => {ULTIMO}.dataset.visto = '1'")
        self.pag.locator('tw-passage').last.locator('tw-link', has_text=texto).first.click()
        self.pag.wait_for_function("() => { const ps = document.querySelectorAll('tw-passage');"
                                   " return ps.length === 1 && !ps[0].dataset.visto; }", timeout=5000)


def etiquetas_escena(p, r):
    """La reacción se maqueta como escena (márgenes, justificado, hueco arriba) y sin HUD (T-136)."""
    etiquetas = (p.pag.evaluate(f"() => {ULTIMO}.getAttribute('tags')") or '').split()
    comprobar(f'{r}: «Comprobación del código» lleva no-hud y escena-sin-titulo (T-136)',
              {'no-hud', 'escena-sin-titulo'} <= set(etiquetas), etiquetas)


def errores_y_reintento(p):
    casos = (('Vacío', 'vacio', 1, False), ('Erróneo', 'erroneo', 2, True), ('Sobrante', 'sobrante', 3, False))
    for enlace, r, intentos, extra in casos:
        p.pulsar(enlace)
        t = p.texto()
        comprobar(f'{r}: reacción común, con su salto de línea y el nivel {intentos}',
                  f'REACCION-{r}\nNIVEL-{intentos}' in t, t)
        comprobar(f'{r}: añadido del cap. 3 {"presente" if extra else "ausente (no existe)"}',
                  ('EXTRA-CAP3-ERRONEO' in t) == extra, t)
        comprobar(f'{r}: solo se puede reintentar', p.enlaces() == ['Introducir código de nuevo'], p.enlaces())
        etiquetas_escena(p, r)
        antes = t.split('Introducir código de nuevo')[0]
        comprobar(f'{r}: sin líneas en blanco antes de la salida (T-120)', not antes.endswith('\n\n'), repr(antes[-40:]))
        p.pulsar('Introducir código de nuevo')
        comprobar(f'{r}: reintentar vuelve a pedir-codigo', 'PEDIR' in p.texto(), p.texto())
    p.pulsar('Incompleto cap4')
    comprobar('incompleto (cap. 4): reacción común', 'REACCION-incompleto' in p.texto(), p.texto())
    comprobar('sin errores de Harlowe (errores)', not p.errores(), p.errores()[:3])


def validos(nav, html):
    for enlace, r, afinidad in (('Válido', 'valido', '60'), ('Desconocido', 'desconocido', '50')):
        p = Partida(nav, html)
        p.pulsar(enlace)
        comprobar(f'{r}: reacción común', f'REACCION-{r}' in p.texto(), p.texto())
        comprobar(f'{r}: sale «Comenzar capítulo 3»', p.enlaces() == ['Comenzar capítulo 3'], p.enlaces())
        etiquetas_escena(p, r)
        antes = p.texto().split('Comenzar capítulo 3')[0]
        comprobar(f'{r}: sin líneas en blanco antes de la salida (T-120)', not antes.endswith('\n\n'), repr(antes[-40:]))
        p.pulsar('Comenzar capítulo 3')
        linea = next((l for l in p.texto().splitlines() if l.startswith('ESTADO;')), '')
        comprobar(f'{r}: va a primera-escena con el código aplicado (afinidad {afinidad}, cordura 4)',
                  'PRIMERA-ESCENA' in p.texto() and linea.split(';')[1:] == [afinidad, '4'], linea)
        comprobar(f'{r}: sin errores de Harlowe', not p.errores(), p.errores()[:3])


REACCIONES = ('vacio', 'sobrante', 'erroneo', 'valido', 'desconocido')   # las que produce el cap. 3


def reacciones_necesarias(raiz=RAIZ):
    """Las reacciones comunes que hacen falta según los capítulos migrados (incompleto, desde el cap. 4)."""
    caps = [int(m.group(1)) for d in glob.glob(os.path.join(raiz, 'Capitulo *', 'fuente'))
            if (m := re.search(r'Capitulo (\d+)', d))]
    return set(REACCIONES) | ({'incompleto'} if any(n >= 4 for n in caps) else set())


def estatico(carpeta=os.path.join(RAIZ, 'shared', 'comun'), raiz=RAIZ):
    """Con texto de verdad en shared/comun/, que estén todas las reacciones comunes (T-077)."""
    nombres = set()
    if os.path.isdir(carpeta):
        for f in sorted(os.listdir(carpeta)):
            if f.endswith('.twee'):
                texto = open(os.path.join(carpeta, f), encoding='utf-8').read()
                nombres |= set(re.findall(r'^:: _frag/codigo/reaccion/(\w+)', texto, re.M))
    if not nombres:
        print('·     shared/comun/ aún no tiene reacciones al código (llegan con T-055): solo se prueba el mecanismo')
        return
    faltan = sorted(reacciones_necesarias(raiz) - nombres)
    comprobar('shared/comun/ tiene todas las reacciones comunes que puede producir un capítulo (T-077)', not faltan,
              'faltan ' + ', '.join(faltan))


def main():
    from playwright.sync_api import sync_playwright
    estatico()
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    base = [os.path.join(RAIZ, 'shared', 'logic'), os.path.join(RAIZ, 'shared', 'juego')]
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        htmls = {}
        for nombre, fuentes in (('completo', [ARNES]), ('sin_reacciones', [os.path.join(ARNES, 'arnes.twee')])):
            htmls[nombre] = os.path.join(tmp, nombre + '.html')
            r = subprocess.run(['tweego', '-o', htmls[nombre], *base, *fuentes], env=env, capture_output=True, text=True)
            comprobar(f'Tweego compila el arnés ({nombre})', r.returncode == 0, r.stderr.strip())
            if r.returncode:
                return
        nav = pw.chromium.launch()
        try:
            errores_y_reintento(Partida(nav, htmls['completo']))
            validos(nav, htmls['completo'])
            p = Partida(nav, htmls['sin_reacciones'])
            p.pulsar('Erróneo')
            comprobar('sin reacción común: el error de montaje se ve en pantalla',
                      'ERROR DE MONTAJE' in p.texto() and p.enlaces() == ['Introducir código de nuevo'], p.texto())
        except Exception as e:
            comprobar('las partidas de prueba llegan al final', False, repr(e)[:300])
        nav.close()


if __name__ == '__main__':
    main()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
