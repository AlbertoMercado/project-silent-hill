#!/usr/bin/env python3
"""Genera el 'paquete de contexto' para una IA a partir de una ficha de pasaje.

Uso:  python3 tools/contexto.py bible/pasajes/mi-ficha.md [--tarea enriquecer|continuidad|harlowe] [--max 1800]

Une, en este orden y sin pasarse del presupuesto de palabras:
  1. contexto-minimo.md   2. estilo.md   3. fichas de los personajes/lugares de la ficha
  4. mundo.md (si cabe)   5. decisiones.md (solo en tareas de Harlowe)   6. la ficha del pasaje
Imprime el paquete por pantalla (pégalo en la IA) y avisa si hubo que recortar algo.
"""
import re, sys, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, 'bible')

def leer(rel):
    p = os.path.join(B, rel)
    return open(p, encoding='utf-8').read().strip() if os.path.exists(p) else ''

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
    out = []
    for f in glob.glob(os.path.join(B, '**', '*.md'), recursive=True):
        t = open(f, encoding='utf-8').read()
        if frontmatter(t).get('id') in ids:
            out.append(re.sub(r'^---\n.*?\n---\n', '', t, flags=re.S).strip())
    return out

def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    ficha_path = args[0]
    tarea = args[args.index('--tarea') + 1] if '--tarea' in args else 'enriquecer'
    maximo = int(args[args.index('--max') + 1]) if '--max' in args else 1800
    ficha = open(ficha_path, encoding='utf-8').read()
    meta = frontmatter(ficha)
    ids = lista(meta.get('personajes', '[]')) + lista(meta.get('lugares', '[]'))
    bloques = [('CONTEXTO MÍNIMO', leer('contexto-minimo.md')), ('GUÍA DE ESTILO', leer('estilo.md'))]
    for e in entidades(ids):
        bloques.append(('CANON DE ENTIDAD', e))
    bloques.append(('MUNDO', leer('mundo.md')))
    if tarea == 'harlowe':
        bloques.append(('DECISIONES / ESTADO', leer('decisiones.md')))
        bloques.append(('REGLAS DE HARLOWE', open(os.path.join(ROOT, 'AGENTS.md'), encoding='utf-8').read()))
    bloques.append(('FICHA DEL PASAJE', re.sub(r'^---\n.*?\n---\n', lambda m: m.group(0), ficha, flags=re.S).strip()))
    # presupuesto: la ficha y los dos primeros bloques son intocables; se recorta del final hacia atrás
    fijos = {0, 1, len(bloques) - 1}
    total = lambda: sum(len(t.split()) for _, t in bloques)
    avisos = []
    i = len(bloques) - 2
    while total() > maximo and i > 1:
        if i not in fijos:
            avisos.append(bloques[i][0])
            bloques[i] = (bloques[i][0], '[omitido por longitud]')
        i -= 1
    for titulo, texto in bloques:
        print(f'\n===== {titulo} =====\n{texto}')
    print(f'\n(Paquete: {total()} palabras; presupuesto {maximo}.' + (f' Omitido: {", ".join(avisos)}.' if avisos else '') + ')', file=sys.stderr)

if __name__ == '__main__':
    main()
