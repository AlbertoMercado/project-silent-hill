#!/usr/bin/env python3
"""Pruebas del lector común de la Verdad (T-043, docs/VERDAD.md, shared/logic/verdad.twee).

Compila con Tweego shared/logic + tests/verdad/ (arnés y fragmentos de prueba), lo juega en Chromium (Playwright)
pulsando enlaces y comprueba: el siguiente fragmento sin leer, la paginación, «completo» = llegar a la última página
en una misma lectura (V-2), que leer a medias no cuenta, que la Verdad suma una sola vez por lectura, la reacción
del fragmento (con la temporal _brazos que le pasa el cierre, T-069) y qué pasa cuando no queda fragmento.

Después (T-177) compila el mismo arnés con los fragmentos reales de shared/verdad/ y los lee enteros, en orden:
cada página sin `tw-error`, las acotaciones entre corchetes de la fuente (//`[clic]`//, docs/HARLOWE-TRAMPAS.md)
visibles con sus corchetes, y cada reacción con los dos valores de su temporal: _brazos «marcados» y «limpios»
(fragmento 1), _cheshire «presente» y «ausente» (fragmento 2) y las tres versiones del 3 (_cheshire y
_charlas_dibujo). Un fragmento nuevo en shared/verdad/ se lee solo;
su reacción, si tiene temporal, necesita su caso en REACCIONES.

Uso: python3 tools/test_verdad.py     (código de salida 0 = todo bien)
"""
import glob
import os
import re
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


# --- Fragmentos reales (T-177) ---------------------------------------------------------------
# Reacción de cada fragmento: (enlace del arnés que cambia la temporal o None, valor, texto que debe salir).
REACCIONES = {
    1: [(None, '_brazos «marcados»', 'La piel está marcada'),
        ('Recargar limpios', '_brazos «limpios»', 'Pero su piel está limpia')],
    2: [(None, '_cheshire «presente»', '¿Qué ocurre?'),
        ('Recargar ausente', '_cheshire «ausente»', '¿Un tinte?')],
    # Llega con _cheshire «ausente», como lo dejó el fragmento 2 (T-217).
    3: [(None, '_cheshire «ausente»', '¿Es… ella?'),
        ('Recargar presente', '_cheshire «presente» y _charlas_dibujo «completas»', 'Él es quien hizo el dibujo'),
        ('Recargar incompletas', '_cheshire «presente» y _charlas_dibujo «incompletas»', '¿Habla de ti?')],
}
PAGINA_RE = re.compile(r'^:: _frag/verdad/(\d+)/pagina/(\d+)\b(.*?)(?=^:: |\Z)', re.M | re.S)


def fragmentos_reales():
    """{fragmento: {página: [acotaciones «[…]»]}} leído de shared/verdad/. Cuenta también las que van sin escapar
    («//[clic]//»): Harlowe las pinta sin corchetes y la prueba falla, que es lo que se quiere."""
    frags = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, 'shared', 'verdad', '*.twee'))):
        with open(f, encoding='utf-8') as fh:
            for m in PAGINA_RE.finditer(fh.read()):
                frags.setdefault(int(m.group(1)), {})[int(m.group(2))] = re.findall(r'//`?(\[[^`\]]*\])`?//', m.group(3))
    return frags


def jugar_reales(p, frags):
    for n in sorted(frags):
        paginas = frags[n]
        p.pulsar('Abrir')
        for i in sorted(paginas):
            txt = p.texto()
            comprobar(f'fragmento {n}, página {i}: sin errores de Harlowe', not p.errores(), p.errores()[:3])
            faltan = [a for a in paginas[i] if a not in txt]
            if paginas[i]:
                comprobar(f'fragmento {n}, página {i}: {len(paginas[i])} acotaciones con sus corchetes',
                          not faltan, faltan)
            if i < max(paginas):
                p.pulsar('Siguiente')
        p.pulsar('Cerrar')
        comprobar(f'fragmento {n} leído completo: Verdad {n}', p.estado() == [str(n), 'true'], p.estado())
        for enlace, valor, frase in REACCIONES.get(n, []):
            if enlace:
                p.pulsar(enlace)
            comprobar(f'fragmento {n}, reacción con {valor}', frase in p.texto() and not p.errores(),
                      p.errores()[:3] or p.texto()[-300:])
        p.pulsar('Volver')
    comprobar('fragmentos reales: sin errores de Harlowe', not p.errores(), p.errores()[:3])


def partida(pw, tmp, nombre, fuentes, juego):
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    html = os.path.join(tmp, nombre + '.html')
    r = subprocess.run(['tweego', '-o', html] + fuentes, env=env, capture_output=True, text=True)
    comprobar(f'Tweego compila el arnés ({nombre})', r.returncode == 0, r.stderr.strip())
    if r.returncode:
        return
    nav = pw.chromium.launch()
    pag = nav.new_page()
    pag.goto('file://' + html)
    pag.wait_for_selector('tw-passage')
    try:
        juego(Partida(pag))
    except Exception as e:  # un enlace que no aparece, por ejemplo
        comprobar(f'la partida ({nombre}) llega al final', False, repr(e)[:300])
    nav.close()


def main():
    from playwright.sync_api import sync_playwright
    logica, pruebas = os.path.join(RAIZ, 'shared', 'logic'), os.path.join(RAIZ, 'tests', 'verdad')
    frags = fragmentos_reales()
    comprobar('hay fragmentos reales en shared/verdad/', bool(frags), frags)
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        partida(pw, tmp, 'prueba', [logica, pruebas], jugar)
        print('-- fragmentos reales de shared/verdad/ (T-177)')
        partida(pw, tmp, 'reales', [logica, os.path.join(pruebas, 'arnes.twee'), os.path.join(RAIZ, 'shared', 'verdad')],
                lambda p: jugar_reales(p, frags))


if __name__ == '__main__':
    main()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
