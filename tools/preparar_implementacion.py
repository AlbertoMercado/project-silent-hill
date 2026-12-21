#!/usr/bin/env python3
"""Comprobación previa a implementar un capítulo (T-131): qué falta y qué herramienta hay que adaptar ANTES de empezar.

Uso:
  python3 tools/preparar_implementacion.py N

Lee la tabla «Pasajes» de `diseno/capN/diseno.md` (columna `ficha`) y, por cada ficha:
  BLOQUEA  la ficha no existe o no está `aprobada` (o después): no se implementa sin texto aprobado.
  AVISO    líneas de la «Narración enriquecida» con formas que `comprobar_pasaje.py` exigiría como texto (T-130).
  ADAPTAR  mecánicas que los tests no saben conducir:
           - un campo `(input: ...)` cuyo enlace de envío (el primer `(link: "…")` después) no está en
             `entradas(N)` de `tools/test_recorridos.py`: sin él, los recorridos no pasan de esa pantalla;
           - la pantalla que pide la clave del capítulo anterior (etiqueta `pedir-codigo`) sin «Entregar la clave»
             en `entradas(N)`: su ficha no lleva el campo en el texto (lo pone el contrato del código,
             docs/CODIGO-ENCADENADO.md §5), así que la regla anterior no la ve (T-187);
           - macros de tiempo, de ratón o de diálogo (`(live:)`, `(after:)`, `(event:)`, `(click:)`, `(mouseover:)`,
             `(prompt:)`, `(confirm:)`, `(dialog:)`…), que `test_recorridos.py` y `jugar_capitulo.py` no simulan.
Lo que sale como ADAPTAR es trabajo de arquitectura (tests y herramientas) y va antes de implementar.
Código de salida 0 = se puede implementar; 1 = hay BLOQUEA o ADAPTAR.
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_ficha as cf  # noqa: E402
import comprobar_grafo as cg  # noqa: E402
import comprobar_pasaje as cp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTAS = ('aprobada', 'implementada', 'verificada')
CAMPO = re.compile(r'\(input(?:-box)?:')
ENVIO = re.compile(r'\(link:\s*"([^"]+)"')
ENVIO_CLAVE = 'Entregar la clave'   # enlace de envío de la clave (docs/CODIGO-ENCADENADO.md §5)
NO_SIMULADAS = ('live', 'after', 'event', 'more', 'click', 'click-replace', 'click-append', 'click-prepend',
                'mouseover', 'mouseout', 'hover-style', 'prompt', 'confirm', 'dialog', 'checkbox', 'dropdown',
                'meter', 'link-rerun', 'cycling-link', 'seq-link')
MACRO = re.compile(r'\((' + '|'.join(re.escape(m) for m in sorted(NO_SIMULADAS, key=len, reverse=True)) + r'):')


def entradas_de(capitulo):
    """Los enlaces de envío que `test_recorridos.py` sabe rellenar en este capítulo."""
    import test_recorridos as tr   # aquí: importa Playwright solo si hace falta
    return set(tr.entradas(capitulo))


def campos(enriquecida):
    """[(línea del campo, texto del enlace de envío o None)] de una narración enriquecida."""
    lineas = enriquecida.split('\n')
    salida = []
    for i, linea in enumerate(lineas):
        if CAMPO.search(linea):
            envio = next((m.group(1) for l in lineas[i:] for m in [ENVIO.search(l)] if m), None)
            salida.append((linea.strip(), envio))
    return salida


def revisar_ficha(texto, entradas):
    """(bloquea, avisos, adaptar) de una ficha."""
    meta, _ = cf.partir(texto)
    if meta is None:
        return ['la ficha no tiene cabecera'], [], []
    bloquea = [] if meta.get('estado') in LISTAS else [f'estado `{meta.get("estado")}`: falta que el autor la apruebe']
    enriquecida = cp.enriquecida_de(texto)
    avisos = cp.formas_dudosas(enriquecida)
    adaptar = []
    for linea, envio in campos(enriquecida):
        if envio is None:
            adaptar.append(f'campo sin enlace de envío `(link: "…")` detrás: {linea}')
        elif envio not in entradas:
            adaptar.append(f'campo `{linea}`: el enlace «{envio}» no está en entradas() de tools/test_recorridos.py')
    if 'pedir-codigo' in texto and ENVIO_CLAVE not in entradas:
        adaptar.append(f'pide la clave (`pedir-codigo`): el enlace «{ENVIO_CLAVE}» no está en entradas() de tools/test_recorridos.py')
    for nombre in sorted(set(MACRO.findall(enriquecida))):
        adaptar.append(f'`({nombre}:)`: los tests no lo simulan')
    return bloquea, avisos, adaptar


def revisar(capitulo, raiz=ROOT, entradas=None):
    """[(pasaje, ficha, bloquea, avisos, adaptar)] y errores generales del diseño."""
    ruta = os.path.join(raiz, 'diseno', f'cap{capitulo}', 'diseno.md')
    if not os.path.exists(ruta):
        return [], [f'no existe diseno/cap{capitulo}/diseno.md']
    filas = cg.tabla(open(ruta, encoding='utf-8').read(), 'Pasajes')
    if filas is None:
        return [], ['el diseño no tiene la tabla «Pasajes»']
    entradas = entradas_de(capitulo) if entradas is None else entradas
    salida = []
    for fila in filas:
        pasaje, ficha = fila[0], (fila[2] if len(fila) > 2 else '')
        ruta_ficha = os.path.join(raiz, ficha) if ficha else ''
        if not ficha or not os.path.isfile(ruta_ficha):
            salida.append((pasaje, ficha or '—', ['no tiene ficha (columna «ficha» de la tabla «Pasajes»)'], [], []))
            continue
        with open(ruta_ficha, encoding='utf-8') as fh:
            salida.append((pasaje, ficha) + revisar_ficha(fh.read(), entradas))
    return salida, []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('capitulo', type=int)
    a = ap.parse_args()
    filas, errores = revisar(a.capitulo)
    for e in errores:
        print(f'ERROR {e}')
    n_bloquea = n_adaptar = n_avisos = 0
    for pasaje, ficha, bloquea, avisos, adaptar in filas:
        if not (bloquea or avisos or adaptar):
            continue
        print(f'== {pasaje}  ({ficha})')
        for tipo, lista in (('BLOQUEA', bloquea), ('ADAPTAR', adaptar), ('AVISO', avisos)):
            for x in lista:
                print(f'   {tipo} {x}')
        n_bloquea, n_adaptar, n_avisos = n_bloquea + len(bloquea), n_adaptar + len(adaptar), n_avisos + len(avisos)
    print(f'\n{len(filas)} pasaje(s) del diseño: {n_bloquea} BLOQUEA, {n_adaptar} ADAPTAR, {n_avisos} AVISO.')
    if errores or n_bloquea or n_adaptar:
        print('No se implementa todavía: primero las fichas aprobadas (BLOQUEA) y las herramientas adaptadas (ADAPTAR).')
        return 1
    print('Se puede implementar.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
