#!/usr/bin/env python3
"""Juega un capítulo compilado en Chromium para probar a mano lo que acabas de implementar (T-005).

Compila el capítulo con Tweego (en una carpeta temporal, con el modo debug de Harlowe para leer variables), entra con
un código y deja una partida que se maneja con funciones cortas. No es un test con dorado: es el arnés que usaron las
fases del cap. 3 para comprobar estado, enlaces, HUD y errores antes de pasar las fichas a «implementada».

Uso como módulo (desde la raíz del repo):
    import sys; sys.path.insert(0, 'tools')
    from jugar_capitulo import Partida
    with Partida(3, extra=['ruta/de/pasajes_de_prueba']) as p:   # extra: carpetas .twee temporales (scratchpad)
        p.empezar('KNIFE')                    # aviso → clave → «Comenzar capítulo 3»
        p.pulsar('Ir a los aseos')            # por texto (exacto o contenido)
        print(p.texto(), p.enlaces(), p.hud(), p.errores())
        print(p.variable('afinidad', 'estado'))   # valor que enseña el panel de depuración de Harlowe
        p.captura('/ruta/scratchpad/aseos.png')

Uso como script (recorrido rápido, imprime cada pantalla):
    python3 tools/jugar_capitulo.py 3 KNIFE "Ir a los aseos" "Volver al hall"
"""
import os
import re
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ULTIMO = "[...document.querySelectorAll('tw-passage')].pop()"


def carpetas(n):
    """Las mismas carpetas que tools/build.sh (capítulo migrado; shared/juego, comun y verdad desde el cap. 3)."""
    inc = ['shared/style', 'shared/logic']
    if os.path.isdir(os.path.join(RAIZ, 'shared', 'aviso')):
        inc.append('shared/aviso')
    if n >= 3:
        inc += [d for d in ('shared/juego', 'shared/comun', 'shared/verdad') if os.path.isdir(os.path.join(RAIZ, d))]
    return [os.path.join(RAIZ, d) for d in inc] + [os.path.join(RAIZ, f'Capitulo {n}', 'fuente')]


class Partida:
    def __init__(self, capitulo, extra=(), ancho=1100, alto=900):
        self.capitulo, self.extra, self.tam = capitulo, list(extra), (ancho, alto)

    def __enter__(self):
        from playwright.sync_api import sync_playwright
        self._tmp = tempfile.TemporaryDirectory()
        html = os.path.join(self._tmp.name, 'capitulo.html')
        env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
        r = subprocess.run(['tweego', '-o', html, *carpetas(self.capitulo), *self.extra], env=env,
                           capture_output=True, text=True)
        if r.returncode:
            raise SystemExit('Tweego no compila: ' + r.stderr.strip())
        s = open(html, encoding='utf-8').read()
        s = re.sub(r'(<tw-storydata\b[^>]*?) options="[^"]*"', r'\1 options="debug"', s, count=1)
        open(html, 'w', encoding='utf-8').write(s)
        self._pw = sync_playwright().start()
        self._nav = self._pw.chromium.launch()
        self.pag = self._nav.new_page(viewport={'width': self.tam[0], 'height': self.tam[1]})
        self.pag.goto('file://' + html)
        self.pag.wait_for_selector('tw-passage')
        return self

    def __exit__(self, *exc):
        self._nav.close()
        self._pw.stop()
        self._tmp.cleanup()

    def pulsar(self, texto, espera=700):
        """Pulsa el enlace del pasaje actual cuyo texto es `texto` o lo contiene (desde JS: el depurador tapa los clics)."""
        self.pag.evaluate('(t) => { const ls = [...' + ULTIMO + '.querySelectorAll("tw-link")];'
                          ' const l = ls.find(x => x.innerText === t) || ls.find(x => x.innerText.includes(t));'
                          ' if (!l) throw new Error("no hay enlace «" + t + "»"); l.click(); }', texto)
        self.pag.wait_for_timeout(espera)

    def escribir(self, valor):
        """Rellena el campo de texto del pasaje actual (la clave de Recapitulación, la combinación de Candado)."""
        self.pag.locator('tw-passage').last.locator('input, textarea').first.fill(valor)

    def empezar(self, codigo):
        self.pulsar('Continuar')
        self.escribir(codigo)
        self.pulsar('Entregar la clave')
        self.pulsar(f'Comenzar capítulo {self.capitulo}')

    def texto(self):
        return self.pag.evaluate(f'() => {ULTIMO}.innerText')

    def enlaces(self):
        return self.pag.evaluate(f'() => [...{ULTIMO}.querySelectorAll("tw-link")].map(x => x.innerText)')

    def hud(self):
        return ' '.join((self.pag.evaluate('() => document.querySelector("#hud")?.innerText') or '').split())

    def errores(self):
        return self.pag.evaluate('() => [...document.querySelectorAll("tw-error")].map(e => e.innerText.slice(0, 150))')

    def variable(self, nombre, ruta=''):
        """Valor de una variable según el panel de depuración («the number 45»). `ruta` filtra por el contenedor
        (p. ej. 'estado' para $estado's afinidad y no $codigo_tablas's afinidad)."""
        return self.pag.evaluate(
            '([n, r]) => { const f = [...document.querySelectorAll("tw-debugger div.variable-row[data-name]")]'
            '.filter(x => x.dataset.name === n && (x.dataset.path || "").includes(r));'
            ' return f.length ? f[0].querySelector(".variable-value").innerText : null; }', [nombre, ruta])

    def captura(self, ruta):
        self.pag.screenshot(path=ruta, full_page=True)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    n, codigo, pasos = int(sys.argv[1]), sys.argv[2], sys.argv[3:]
    with Partida(n) as p:
        p.empezar(codigo)
        print(f'== inicio  enlaces={p.enlaces()}  hud="{p.hud()}"  errores={p.errores()}')
        for paso in pasos:
            p.pulsar(paso)
            print(f'== {paso}  enlaces={p.enlaces()}  hud="{p.hud()}"  errores={p.errores()}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
