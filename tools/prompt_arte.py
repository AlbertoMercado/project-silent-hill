#!/usr/bin/env python3
"""Monta el prompt de una imagen para Gemini a partir de la guía de arte (`diseno/arte/`).

Uso:
  python3 tools/prompt_arte.py --estilo hoja --personajes valerie --escena "second pose: …; third pose: …"
  python3 tools/prompt_arte.py --estilo anime --personajes samantha,cheshire --escena "…" [--encuadre "…"]
  python3 tools/prompt_arte.py --estilo poster --personajes samantha,cheshire,marta --escena "…"
  python3 tools/prompt_arte.py --estilo dibujo-justin --escena "…"
  python3 tools/prompt_arte.py --lista       # estilos y personajes, con el estado de cada ficha

El prompt se compone siempre igual: el bloque de estilo (`hoja` y `poster` llevan además `anime` delante), la
descripción de cada personaje tal cual está en su ficha (`personajes/<id>.md`, bloque bajo «## Descripción»), la escena,
el encuadre y el bloque `siempre`. Después imprime las imágenes que hay que ADJUNTAR en Gemini (las «Referencias» de cada
ficha) y avisa de las fichas que no están `aprobada`. La escena y el encuadre se escriben en inglés.
Ver `diseno/arte/README.md`. Código de salida 0 = prompt listo; 1 = falta algo (estilo, ficha o descripción).
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTE = os.path.join(ROOT, 'diseno', 'arte')
CON_ANIME = {'hoja', 'poster'}   # estilos que se usan encima de `anime`


def bloques(texto):
    """{título de sección: primer bloque de código bajo él} de un .md."""
    out = {}
    for m in re.finditer(r'^## (.+?)\s*$(.*?)(?=^## |\Z)', texto, re.S | re.M):
        codigo = re.search(r'```\w*\n(.*?)```', m.group(2), re.S)
        if codigo:
            out[m.group(1).strip()] = codigo.group(1).strip()
    return out


def lista_de(texto, seccion):
    m = re.search(rf'^## {re.escape(seccion)}\s*$(.*?)(?=^## |\Z)', texto, re.S | re.M)
    return [l[2:].strip() for l in (m.group(1).splitlines() if m else []) if l.startswith('- ') and not l[2:].startswith('(')]


def estilos(arte=ARTE):
    with open(os.path.join(arte, 'estilo.md'), encoding='utf-8') as fh:
        return bloques(fh.read())


def ficha(id_, arte=ARTE):
    """dict con estado, descripcion, referencias y nunca; None si no existe."""
    ruta = os.path.join(arte, 'personajes', f'{id_}.md')
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding='utf-8') as fh:
        texto = fh.read()
    estado = re.search(r'^estado:\s*(\S+)', texto, re.M)
    desc = bloques(texto).get('Descripción', '')
    return dict(estado=estado.group(1) if estado else '?', descripcion='' if desc.startswith('(') else desc,
                referencias=lista_de(texto, 'Referencias'))


def montar(estilo, personajes, escena='', encuadre='', arte=ARTE):
    """(prompt, referencias, avisos, errores)."""
    est = estilos(arte)
    errores, avisos, partes, refs = [], [], [], []
    if estilo not in est or estilo == 'siempre':
        return '', [], [], [f'estilo «{estilo}» no existe en diseno/arte/estilo.md']
    if estilo in CON_ANIME:
        partes.append(est['anime'])
    partes.append(est[estilo])
    for id_ in personajes:
        f = ficha(id_, arte)
        if f is None:
            errores.append(f'no hay ficha diseno/arte/personajes/{id_}.md')
        elif not f['descripcion']:
            errores.append(f'la ficha de {id_} no tiene descripción todavía (estado `{f["estado"]}`)')
        else:
            partes.append(f['descripcion'])
            refs += f['referencias']
            if f['estado'] != 'aprobada':
                avisos.append(f'la ficha de {id_} está en `{f["estado"]}`, no `aprobada`')
    if escena:
        partes.append('Scene: ' + escena.strip())
    if encuadre:
        partes.append('Framing: ' + encuadre.strip())
    partes.append(est['siempre'])
    faltan = [r for r in refs if not os.path.exists(os.path.join(ROOT, r))]
    avisos += [f'la referencia no existe: {r}' for r in faltan]
    return '\n\n'.join(partes), refs, avisos, errores


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--estilo', default='anime')
    ap.add_argument('--personajes', default='', help='ids separados por comas (diseno/arte/personajes/<id>.md)')
    ap.add_argument('--escena', default='')
    ap.add_argument('--encuadre', default='')
    ap.add_argument('--lista', action='store_true')
    a = ap.parse_args()
    if a.lista:
        print('Estilos:', ', '.join(e for e in estilos() if e != 'siempre'))
        print('Personajes:')
        for f in sorted(os.listdir(os.path.join(ARTE, 'personajes'))):
            if f.endswith('.md'):
                print(f'  {f[:-3]:<10} {ficha(f[:-3])["estado"]}')
        return 0
    ids = [p.strip() for p in a.personajes.split(',') if p.strip()]
    prompt, refs, avisos, errores = montar(a.estilo, ids, a.escena, a.encuadre)
    for e in errores:
        print(f'ERROR {e}')
    if errores:
        return 1
    print('===== PROMPT (pégalo tal cual en Gemini) =====\n')
    print(prompt)
    print('\n===== ADJUNTA ESTAS IMÁGENES =====')
    for r in refs or ['(ninguna)']:
        print(f'  - {r}')
    for av in avisos:
        print(f'AVISO {av}')
    print('\nSi la apruebas: guárdala con `python3 tools/imagen_arte.py guardar` en Concept Art/ con su versión y apunta el prompt en diseno/arte/registro.md.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
