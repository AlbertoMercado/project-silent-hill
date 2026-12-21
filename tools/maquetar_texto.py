#!/usr/bin/env python3
"""Maquetación del texto (bible/estilo.md, «Maquetación»; T-141, T-142): líneas vacías entre narración, diálogo y opciones.

La regla, como en los caps. 1 y 2:
  - la narración va seguida, sin líneas vacías entre párrafos;
  - un bloque de diálogo lleva una línea vacía antes y, si sigue narración, otra después;
  - las líneas de diálogo seguidas van juntas, sin línea vacía entre ellas;
  - las opciones de un pasaje van tras una línea vacía.

Se mira la fuente línea a línea. Cada línea es:
  N  narración (texto visible que no es diálogo),
  D  diálogo (empieza por la etiqueta de hablante con color, `(text-colour:…)[Nombre:]`, también dentro de un hook),
  O  opción (`[[…]]`, `(link…`, `(click…`, también dentro de un `(if:)[…]`),
  X  código sin texto visible (`(set:)`, `(display:)`, `{`, `}`, `]`, un gancho con nombre `|opciones>[…]`, comentarios…) o un bloque HTML propio
     (`<span class="titulo">`, un documento en `<div class="pagina-libro">`), que va con sus líneas vacías.
Solo se juzgan dos líneas con texto separadas únicamente por líneas vacías: N-N y D-D sin vacía; N-D y D-N con una;
N u D seguida de la primera opción, con una. Entre medias de una línea X no se juzga nada (el código puede pintar
cualquier cosa), ni tras una línea que acaba en «\\» (Harlowe la une con la siguiente). Por eso las opciones que pinta
un fragmento aparte (p. ej. la salida de «Comprobación del código») no las ve: se revisan a mano.

En las fichas (.md) se miran «Narración» y «Narración enriquecida», hasta «**Enlaces**». No se juzgan las hojas de
estilo, los scripts ni el aviso de contenido (texto de la interfaz, no de la historia), ni su ficha.

Uso:
  python3 tools/maquetar_texto.py <ficheros o carpetas .twee/.md>...           # lista lo que no cumple (sale 1 si hay algo)
  python3 tools/maquetar_texto.py --aplicar <ficheros o carpetas .twee/.md>... # pone y quita las líneas vacías

--aplicar solo cambia líneas vacías: el texto queda idéntico (se comprueba antes de escribir).
Prueba: python3 tools/test_maquetar_texto.py
"""
import glob
import os
import re
import sys

APERTURA_HOOK = re.compile(r'\((if|else-if|unless|else|when|elseif):')
OPCION = re.compile(r'(\[\[|\((link|click|cycling-link|dropdown)[\w-]*:|<div class="nav-libro")')
DIALOGO = re.compile(r'\(text-colou?r:[^)]*\)\[')
GANCHO_NOMBRE = re.compile(r'\|\w+>\[')   # gancho con nombre de Harlowe, `|opciones>[` (T-191)
SECCIONES_FICHA = ('## Narración', '## Narración enriquecida')


def _fin_macro(s, i):
    """Índice tras la macro que empieza en s[i] (paréntesis equilibrados, sin contar los de las cadenas)."""
    depth, j, en_cadena = 0, i, False
    while j < len(s):
        c = s[j]
        if c == '"':
            en_cadena = not en_cadena
        elif not en_cadena:
            depth += (c == '(') - (c == ')')
            if depth == 0:
                return j + 1
        j += 1
    return len(s)


def _sin_aperturas(s):
    """Quita lo que abre o cierra un hook al principio de la línea: `}`, `{`, `]`, `(if: …)[`, `(else:)[`, un gancho con
    nombre `|opciones>[` y `(if: …)|opciones>[` (T-191)…"""
    while True:
        s = s.lstrip()
        if s[:1] in ('{', '}', ']'):
            s = s[1:]
            continue
        m = GANCHO_NOMBRE.match(s)
        if m:
            s = s[m.end():]
            continue
        m = APERTURA_HOOK.match(s)
        if m:
            j = _fin_macro(s, 0)
            if s[j:j + 1] == '[':
                s = s[j + 1:]
                continue
            m = GANCHO_NOMBRE.match(s, j)
            if m:
                s = s[m.end():]
                continue
        return s


def _texto_visible(s):
    """¿Queda texto para el jugador tras quitar macros, etiquetas HTML y marcas?"""
    out, i = [], 0
    while i < len(s):
        if re.match(r'\([\w-]+:', s[i:]):
            i = _fin_macro(s, i)
            continue
        out.append(s[i])
        i += 1
    t = re.sub(r'\|\w+>|<\w+\|', '', ''.join(out))   # nombres de gancho: |nombre>[…] y […]<nombre|
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'[\[\]{}\\]|\$\w+|\b_\w+', '', t)
    return bool(re.search(r'\w', t))


def clase(linea):
    """'B' vacía, 'N' narración, 'D' diálogo, 'O' opción, 'X' código o cabecera."""
    s = linea.strip()
    if not s:
        return 'B'
    if s.startswith('::') or s.startswith('<!--'):
        return 'X'
    r = _sin_aperturas(s)
    if OPCION.match(r):
        return 'O'
    if DIALOGO.match(r):
        return 'D'
    if re.match(r'<(div|span|h\d|p|blockquote|table)\b', r):
        return 'X'   # bloque propio (título, documento sobre papel): no se juzga lo que lo rodea
    return 'N' if _texto_visible(r) else 'X'


def _sin_comentarios(texto):
    """Quita <!-- … --> conservando los saltos de línea (mismo número de líneas)."""
    return re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), texto, flags=re.S)


QUIERE = {('N', 'N'): 0, ('D', 'D'): 0, ('N', 'D'): 1, ('D', 'N'): 1, ('N', 'O'): 1, ('D', 'O'): 1}
NOMBRE = {'N': 'narración', 'D': 'diálogo', 'O': 'opciones'}


def problemas(texto):
    """[(línea 1-based, vacías que hay, vacías que tocan, mensaje, índice de la línea anterior)]."""
    lineas = texto.split('\n')
    limpias = _sin_comentarios(texto).split('\n')
    papel = _en_papel(limpias)
    out, prev, vacias = [], None, 0
    for i, l in enumerate(limpias):
        k = 'X' if papel[i] and l.strip() else clase(l)
        if k == 'B':
            vacias += 1
            continue
        if prev is not None and not lineas[prev].rstrip().endswith('\\'):
            par = (clase(limpias[prev]), k)
            if par in QUIERE and vacias != QUIERE[par]:
                quiere = QUIERE[par]
                msg = (f'{NOMBRE[par[0]]} → {NOMBRE[par[1]]}: '
                       + ('sobra la línea vacía' if quiere == 0 else 'falta una línea vacía' if vacias == 0
                          else f'{vacias} líneas vacías, toca una'))
                out.append((i + 1, vacias, quiere, msg, prev))
        prev, vacias = i, 0
    return out


def _en_papel(lineas):
    """Por línea: ¿está dentro de un documento en papel de varias líneas (`<div class="pagina-libro">` … `</div>`)?
    Un documento tiene su propia maquetación (el diario, el expediente), así que no se juzga."""
    out, dentro = [], 0
    for l in lineas:
        abre = len(re.findall(r'<div class="pagina-libro', l))
        if dentro or abre:
            out.append(True)
            dentro += len(re.findall(r'<div\b', l)) - len(re.findall(r'</div>', l))
            dentro = max(dentro, 0)
        else:
            out.append(False)
    return out


def maquetar(texto):
    """El mismo texto con las líneas vacías de la regla (solo entre los pares que juzga `problemas`)."""
    lineas = texto.split('\n')
    for n, _, quiere, _, prev in reversed(problemas(texto)):
        lineas[prev + 1:n - 1] = [''] * quiere
    return '\n'.join(lineas)


NO_NARRATIVOS = {'Aviso de contenido'}   # texto de la interfaz, no de la historia


def _pasajes(lineas):
    """[(inicio, fin, se_juzga)] de cada pasaje de un .twee (la cabecera va en el tramo y cuenta como X).
    No se juzgan las hojas de estilo, los scripts ni los pasajes de NO_NARRATIVOS."""
    cab = [i for i, l in enumerate(lineas) if l.startswith('::')]
    tramos = [(0, cab[0] if cab else len(lineas), False)] if not cab or cab[0] > 0 else []
    for k, i in enumerate(cab):
        fin = cab[k + 1] if k + 1 < len(cab) else len(lineas)
        m = re.match(r'::\s*(.*?)\s*(\[([^\]]*)\])?\s*(\{.*\})?\s*$', lineas[i])
        nombre, etiquetas = m.group(1), (m.group(3) or '').split()
        juzgar = nombre not in NO_NARRATIVOS and not {'stylesheet', 'script'} & set(etiquetas)
        tramos.append((i, fin, juzgar))
    return tramos


def _tramos_ficha(texto):
    """[(inicio, fin)] de índices de línea de «Narración» y «Narración enriquecida», hasta «**Enlaces**»."""
    lineas, tramos, ini = texto.split('\n'), [], None
    for i, l in enumerate(lineas + ['## fin']):
        if l.startswith('## ') or l.strip() == '**Enlaces**':
            if ini is not None:
                tramos.append((ini, i))
                ini = None
            if l.rstrip() in SECCIONES_FICHA:
                ini = i + 1
    return tramos


def revisar_fichero(ruta, aplicar=False):
    """[(línea, mensaje)] de lo que no cumple; con aplicar, reescribe el fichero."""
    with open(ruta, encoding='utf-8') as fh:
        texto = fh.read()
    if ruta.endswith('.md'):
        lineas = texto.split('\n')
        hallazgos, nuevas, ult = [], [], 0
        pasaje = re.search(r'^pasaje:\s*(.+?)\s*$', texto, re.M)
        tramos = [] if pasaje and pasaje.group(1) in NO_NARRATIVOS else _tramos_ficha(texto)
        for ini, fin in tramos:
            tramo = '\n'.join(lineas[ini:fin])
            hallazgos += [(ini + p[0], p[3]) for p in problemas(tramo)]
            nuevas += lineas[ult:ini] + maquetar(tramo).split('\n')
            ult = fin
        nuevo = '\n'.join(nuevas + lineas[ult:])
    else:
        lineas = texto.split('\n')
        hallazgos, nuevas = [], []
        for ini, fin, juzgar in _pasajes(lineas):
            tramo = '\n'.join(lineas[ini:fin])
            if juzgar:
                hallazgos += [(ini + p[0], p[3]) for p in problemas(tramo)]
                tramo = maquetar(tramo)
            nuevas += tramo.split('\n')
        nuevo = '\n'.join(nuevas)
    if aplicar and nuevo != texto:
        if re.sub(r'\n+', '\n', nuevo) != re.sub(r'\n+', '\n', texto):
            raise SystemExit(f'{ruta}: --aplicar cambiaría algo más que líneas vacías; no se escribe')
        with open(ruta, 'w', encoding='utf-8') as fh:
            fh.write(nuevo)
    return hallazgos


def ficheros(rutas):
    out = []
    for r in rutas:
        if os.path.isdir(r):
            out += sorted(glob.glob(os.path.join(r, '**', '*.twee'), recursive=True))
            out += sorted(glob.glob(os.path.join(r, '**', '*.md'), recursive=True))
        else:
            out.append(r)
    return out


def main(args):
    aplicar = '--aplicar' in args
    rutas = [a for a in args if a != '--aplicar']
    if not rutas:
        print(__doc__)
        return 2
    total = 0
    for f in ficheros(rutas):
        hallazgos = revisar_fichero(f, aplicar)
        for n, msg in hallazgos:
            print(f'{f}:{n}: {msg}')
        total += len(hallazgos)
    print(f'\n{total} línea(s) {"corregidas" if aplicar else "que no siguen la maquetación"}.')
    return 0 if aplicar or total == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
