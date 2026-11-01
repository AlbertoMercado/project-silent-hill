#!/usr/bin/env python3
"""Paquete de contexto para una IA, sacado de la Biblia.

Uso directo:  python3 tools/contexto.py <ficha-o-propuesta.md> [--modo escena|ficha|harlowe|canon] [--max N]
(normalmente no se usa solo: lo invoca tools/prompt.py)

Modos (qué entra en el paquete, por orden de prioridad; lo último se recorta primero si no cabe):
  escena   contexto-minimo, estilo, entidades de la ficha, mundo
  ficha    contexto-minimo, entidades, mundo, decisiones, hilos
  harlowe  contexto-minimo, estilo, entidades, decisiones, reglas de AGENTS.md
  canon    contexto-minimo, control-calidad, entidades, mundo, cronología, hilos, pendientes, decisiones
"""
import re, sys, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, 'bible')

MODOS = {
    #            (fichero o @token,           titulo,                    fijo)
    'escena':  [('contexto-minimo.md', 'CONTEXTO MÍNIMO', True), ('estilo.md', 'GUÍA DE ESTILO', True),
                ('@entidades', 'CANON DE ENTIDADES', False), ('mundo.md', 'MUNDO', False)],
    'ficha':   [('contexto-minimo.md', 'CONTEXTO MÍNIMO', True), ('@entidades', 'CANON DE ENTIDADES', False),
                ('mundo.md', 'MUNDO', False), ('decisiones.md', 'DECISIONES / ESTADO', False), ('hilos.md', 'HILOS ABIERTOS', False)],
    'harlowe': [('contexto-minimo.md', 'CONTEXTO MÍNIMO', True), ('estilo.md', 'GUÍA DE ESTILO', False),
                ('@entidades', 'CANON DE ENTIDADES', False), ('decisiones.md', 'DECISIONES / ESTADO', True),
                ('@reglas', 'REGLAS DEL PROYECTO (AGENTS.md)', True)],
    'canon':   [('contexto-minimo.md', 'CONTEXTO MÍNIMO', True), ('control-calidad.md', 'CONTROLES DE CALIDAD', True),
                ('@entidades', 'CANON DE ENTIDADES', False), ('mundo.md', 'MUNDO', False), ('cronologia.md', 'CRONOLOGÍA', False),
                ('hilos.md', 'HILOS ABIERTOS', False), ('pendientes.md', 'PENDIENTES', False), ('decisiones.md', 'DECISIONES / ESTADO', False)],
}
PRESUPUESTO = {'escena': 1800, 'ficha': 2000, 'harlowe': 2400, 'canon': 3400}
ALIAS = {'enriquecer': 'escena', 'continuidad': 'escena'}

def leer(rel):
    p = os.path.join(B, rel)
    return open(p, encoding='utf-8').read().strip() if os.path.exists(p) else ''

def sin_frontmatter(t):
    return re.sub(r'^---\n.*?\n---\n', '', t, flags=re.S).strip()

def frontmatter(texto):
    m = re.match(r'---\n(.*?)\n---\n', texto, re.S)
    meta = {}
    if m:
        for linea in m.group(1).splitlines():
            linea = linea.split('#')[0].rstrip()
            if ':' in linea:
                k, v = linea.split(':', 1)
                meta[k.strip()] = v.strip()
    return meta

def lista(v):
    return [x.strip() for x in v.strip('[]').split(',') if x.strip()]

def entidades(ids):
    """Fichas de personajes/lugares. Sin ids: todas (útil en las tareas de canon)."""
    out = []
    for f in sorted(glob.glob(os.path.join(B, '**', '*.md'), recursive=True)):
        if os.sep + 'pasajes' + os.sep in f or os.sep + 'propuestas' + os.sep in f:
            continue
        t = open(f, encoding='utf-8').read()
        meta = frontmatter(t)
        if meta.get('tipo') in ('personaje', 'lugar') and (not ids or meta.get('id') in ids):
            out.append(sin_frontmatter(t))
    return out

def paquete(texto_entrada, modo, maximo=None):
    """Devuelve (texto_del_paquete, palabras, lista_de_omitidos)."""
    modo = ALIAS.get(modo, modo)
    if modo not in MODOS:
        raise SystemExit(f'Modo desconocido: {modo}. Disponibles: {", ".join(MODOS)}')
    maximo = maximo or PRESUPUESTO[modo]
    meta = frontmatter(texto_entrada)
    ids = lista(meta.get('personajes', '[]')) + lista(meta.get('lugares', '[]'))
    bloques = []
    for fuente, titulo, fijo in MODOS[modo]:
        if fuente == '@entidades':
            contenido = '\n\n'.join(entidades(ids))
        elif fuente == '@reglas':
            contenido = open(os.path.join(ROOT, 'AGENTS.md'), encoding='utf-8').read().strip()
        else:
            contenido = leer(fuente)
        if contenido:
            bloques.append([titulo, contenido, fijo])
    palabras = lambda: sum(len(c.split()) for _, c, _ in bloques)
    omitidos = []
    for b in reversed(bloques):
        if palabras() <= maximo:
            break
        if not b[2]:
            omitidos.append(b[0]); b[1] = '[omitido por longitud]'
    salida = '\n\n'.join(f'===== {t} =====\n{c}' for t, c, _ in bloques)
    return salida, palabras(), omitidos

def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    modo = a[a.index('--modo') + 1] if '--modo' in a else 'escena'
    maximo = int(a[a.index('--max') + 1]) if '--max' in a else None
    if '--tarea' in a:  # compatibilidad con la versión anterior
        modo = a[a.index('--tarea') + 1]
    texto, n, om = paquete(open(a[0], encoding='utf-8').read(), modo, maximo)
    print(texto)
    print(f'\n(Paquete: {n} palabras' + (f'. Omitido por longitud: {", ".join(om)}' if om else '') + ')', file=sys.stderr)

if __name__ == '__main__':
    main()
