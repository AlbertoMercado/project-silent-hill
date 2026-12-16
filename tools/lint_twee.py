#!/usr/bin/env python3
"""Linter minimo para proyectos Twee3 + Harlowe.
Uso: python lint_twee.py "Capitulo N/fuente" shared/logic   (carpetas o ficheros .twee; se tratan como UN proyecto)
Comprueba: enlaces rotos, pasajes vacios, pasajes inalcanzables (los de etiqueta «biblioteca» cuentan como raíz),
variables leidas y nunca escritas / escritas y nunca leidas, nombres duplicados y saltos dobles (<br> al final de una
línea fuera de { }, T-147).
Enlaces que se reconocen (T-059, docs/ROLES.md): [[ ]], (goto:/display:/link-goto:/go-to:/include:) con texto literal,
prefijos dinámicos ("Página " + ...), (set:_destino to "X") (la temporal _destino es siempre un pasaje al que se va,
p. ej. la de _frag/verdad/enlace_abrir) y, si un pasaje muestra con (display:) una tabla con la etiqueta «datos», los
valores literales de la clave "pasaje" de esa tabla (p. ej. el menú del hall del cap. 3 y _datos/cap3/destinos).
"""
import re, sys, json
from collections import defaultdict

HEAD = re.compile(r'^:: (.+?)(?: \[(.*?)\])?(?: (\{.*\}))?\s*$')

def parse(path):
    passages, cur = {}, None
    dups = []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        m = HEAD.match(line) if line.startswith(':: ') else None
        if m:
            name = m.group(1).strip()
            tags = (m.group(2) or '').split()
            if name in passages: dups.append(name)
            cur = passages[name] = {'tags': tags, 'text': []}
        elif cur is not None:
            cur['text'].append(line)
    for p in passages.values():
        p['text'] = '\n'.join(p['text']).strip()
    return passages, dups, path

DYN = re.compile(r'\((?:goto|display|link-goto|go-to|include):\s*"([^"]*)"\s*\+')
def dyn_prefixes(text):
    return set(DYN.findall(text))

def targets(text):
    out = set()
    for m in re.finditer(r'\[\[(.+?)\]\]', text):
        t = m.group(1)
        if '|' in t: t = t.split('|')[-1]
        elif '->' in t: t = t.split('->')[-1]
        out.add(t.strip())
    for m in re.finditer(r'\((?:goto|display|link-goto|go-to|include):\s*(?:"[^"]*",\s*)?"([^"]+)"(?!\s*\+)', text):
        out.add(m.group(1))
    out |= set(DESTINO.findall(text))
    return out

DESTINO = re.compile(r'\(set:\s*_destino\s+to\s+"([^"]+)"\s*\)')   # T-059: temporal _destino = pasaje al que se va
PASAJE_DATOS = re.compile(r'"pasaje"\s*,\s*"([^"]+)"')               # T-059: columna "pasaje" de una tabla de datos

def destinos_datos(p):
    """Valores literales de la clave "pasaje" de una tabla de datos (etiqueta «datos»); vacío si no es tabla."""
    return set(PASAJE_DATOS.findall(p['text'])) if 'datos' in p['tags'] else set()

def all_targets(text, passages):
    """targets() más los destinos de las tablas de datos que el pasaje muestra con (display:) (T-059)."""
    out = targets(text)
    for t in list(out):
        if t in passages:
            out |= destinos_datos(passages[t])
    return out

VAR_SET = re.compile(r'\((?:set|put):\s*((?:\$\w+\s*,?\s*)+)\s*to', re.I)
def set_vars(text):
    s = set(re.findall(r'\((?:set|put):\s*\$(\w+)', text))
    s |= set(re.findall(r'bind\s+\$(\w+)', text))
    return s

def read_vars(text):
    allv = re.findall(r'\$(\w+)', text)
    return set(allv)

def saltos_dobles(text):
    """Líneas que acaban en <br> fuera de un bloque { } (T-147, docs/HARLOWE-TRAMPAS.md): Harlowe suma el <br> al
    salto de la propia línea y deja una línea en blanco. Dentro de { } los saltos del código no cuentan, y con \\ al
    final la línea se une a la siguiente, así que esas no salen. Los comentarios <!-- --> no se miran."""
    text = re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), text, flags=re.S)
    out, nivel = [], 0
    for linea in text.split('\n'):
        for c in linea:
            if c == '{': nivel += 1
            elif c == '}': nivel = max(0, nivel - 1)
        if nivel == 0 and linea.rstrip().endswith('<br>'):
            out.append(linea.strip())
    return out

def collect(paths):
    import os, glob
    files = []
    for p in paths:
        files += sorted(glob.glob(os.path.join(p, '**', '*.twee'), recursive=True)) if os.path.isdir(p) else [p]
    passages, dups = {}, []
    for f in files:
        ps, d, _ = parse(f)
        dups += d + [n for n in ps if n in passages]
        passages.update(ps)
    return passages, dups, files

def main(paths):
    for path in [' + '.join(paths)]:
        passages, dups, files = collect(paths)
        print('=' * 70); print(path); print('=' * 70)
        special = {n for n, p in passages.items() if set(p['tags']) & {'startup', 'header', 'footer', 'stylesheet', 'script'} or n in ('StoryTitle', 'StoryData')}
        start = 'Inicio' if 'Inicio' in passages else None
        m = re.search(r'"start":\s*"([^"]+)"', passages.get('StoryData', {}).get('text', ''))
        if m: start = m.group(1)
        graph = {n: all_targets(p['text'], passages) for n, p in passages.items()}
        prefixes = set()
        for p in passages.values(): prefixes |= dyn_prefixes(p['text'])
        for n in passages:
            if any(n.startswith(pr) for pr in prefixes if pr):
                for m_, pm in passages.items():
                    if dyn_prefixes(pm['text']) and any(n.startswith(pr) for pr in dyn_prefixes(pm['text']) if pr):
                        graph[m_].add(n)
        print(f'Pasajes: {len(passages)} | inicio: {start}')
        if dups: print('DUPLICADOS:', dups)
        print('\n[Enlaces rotos]')
        for n, ts in graph.items():
            for t in sorted(ts):
                if t not in passages and not re.search(r'[$_(]', t):
                    print(f'  {n!r} -> {t!r}')
        print('\n[Pasajes vacios]')
        for n, p in passages.items():
            if not p['text'] and n not in special: print(' ', n)
        print('\n[Pasajes inalcanzables]')
        # Pasajes de biblioteca (shared/logic, etiqueta «biblioteca»): se compilan en todos los capítulos aunque uno no los use
        biblioteca = [n for n, p in passages.items() if 'biblioteca' in p['tags']]
        seen, stack = set(), [start] + [n for n in special] + biblioteca
        while stack:
            n = stack.pop()
            if n in seen or n not in passages: continue
            seen.add(n); stack += list(graph[n])
        for n in passages:
            if n not in seen: print(' ', n)
        print('\n[Pasajes usados solo via (display:) / fragmentos]')
        disp = set()
        for n, p in passages.items():
            disp |= set(re.findall(r'\(display:\s*"([^"]+)"', p['text']))
        print(' ', sorted(d for d in disp if d in passages))
        print('\n[Variables]')
        sets, reads = defaultdict(set), defaultdict(set)
        for n, p in passages.items():
            for v in set_vars(p['text']): sets[v].add(n)
            for v in read_vars(p['text']): reads[v].add(n)
        for v in sorted(set(sets) | set(reads)):
            only_set_here = reads[v] <= sets[v]
            if v not in sets:
                print(f'  LEIDA y NUNCA escrita: ${v}  en {sorted(reads[v])}')
            elif only_set_here and v not in ('codigo_final', 'codigo_cadena'):  # codigo_cadena: vuelta de _frag/codigo/generar_registro
                print(f'  ESCRITA y NUNCA leida: ${v}  en {sorted(sets[v])}')
        print('\n[Variables con posible typo (nombres casi iguales)]')
        names = sorted(set(sets) | set(reads))
        import difflib
        for i, a in enumerate(names):
            for b in names[i+1:]:
                if difflib.SequenceMatcher(None, a, b).ratio() > 0.9 and a != b:
                    print(f'  ${a} ~ ${b}')
        print('\n[Saltos dobles: <br> al final de una línea, fuera de { } y sin \\ (T-147)]')
        for n, p in passages.items():
            if n in special: continue
            for linea in saltos_dobles(p['text']):
                print(f'  {n!r}: {linea}')
        print('\n[Pasajes que mutan estado y se pueden re-visitar (set: fuera de (link:))]')
        for n, p in passages.items():
            if n in special: continue
            t = re.sub(r'\(link:[^)]*\)\[.*?\]', '', p['text'], flags=re.S)
            if re.search(r'\(set:\s*\$(cordura|inventario)\b', t) and 'cordura' in t:
                print(' ', n)
        print()

if __name__ == '__main__':
    main(sys.argv[1:])
