#!/usr/bin/env python3
"""Revisión mecánica de texto narrativo (sin IA) con informe en semáforo OK / AVISO / BLOQUEA.

Uso:
  python3 tools/revisar_texto.py diseno/cap3/fichas/hall.md       # revisa «Narración enriquecida» y la compara con «Narración»
  python3 tools/revisar_texto.py "Capitulo 2/fuente"              # revisa cada pasaje de los .twee
  python3 tools/revisar_texto.py texto.txt
  python3 tools/revisar_texto.py ficha.md --ortografia            # además, ortografía si hay diccionario (ver abajo)

BLOQUEA (el código de salida es 1; rompe el juego):
  corchetes [ ] o paréntesis ( ) sin pareja, «<!--» sin cerrar, enlaces o macros distintos entre
  «Narración» y «Narración enriquecida».
AVISO (nunca bloquea; lo decide el autor):
  espaciado y puntuación (doble espacio, espacio antes de coma, falta de espacio tras signo),
  ¿? ¡! y comillas sin pareja, palabra repetida seguida, formato de diálogo (raya, color del
  hablante según bible/estilo.md), comillas rectas, palabras comodín, adverbios en -mente
  encadenados, más de una comparación por párrafo, nombres de canon mal escritos,
  longitud fuera de ±20 % de «Narración», diálogos cambiados respecto a «Narración».
NO se comprueba todavía: el tiempo verbal (depende de resolver P-03 en bible/pendientes.md).
Ortografía: opcional con --ortografia; usa `spellchecker` (pip install "pyspellchecker<0.8") si está
instalado y `tools/diccionario-proyecto.txt` como lista de palabras propias del proyecto.
Si no hay diccionario se avisa de que se ha omitido. Desde la 0.8, pyspellchecker trae un diccionario
español solo con lemas (sin plurales ni conjugaciones: marca «padres», «había», «dijo»): si lo detecta,
también se omite y se avisa (T-114). Límite conocido: no ve las tildes que faltan cuando la forma sin
tilde también es palabra o está en el diccionario («esta», «mi», «observo», «habia»); esas las revisa
quien lee. Es provisional: la solución es Hunspell es_ES (docs/informes/T-009-revision-texto.md, T-056).
"""
import argparse
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_ficha as cf  # noqa: E402
import lint_twee as lt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OK, AVISO, BLOQUEA = 'OK', 'AVISO', 'BLOQUEA'

HABLANTES = [(r'samantha', 'yellow'), (r'cheshire|chica', 'purple'), (r'hartmann|voz', 'navy'), (r'marta|enfermera', 'red')]
COMODIN = [r'extra[ñn]\w*', r'inquietante\w*', r'de repente', r'de pronto', r'misterios[oa]\w*']
EXTRAS_CANON = ['Sam', 'Samuel', 'Blackwood']
NO_SON_NOMBRES = {'mujer'}  # ids de bible/personajes que son nombres comunes
HABLANTE_RE = re.compile(r'\(text-colour:\s*(\w+)\)\[([^\]]*)\]')


# ------------------------------------------------------------------ utilidades
def nombres_canon():
    nombres = set(EXTRAS_CANON)
    for f in glob.glob(os.path.join(ROOT, 'bible', 'personajes', '*.md')):
        with open(f, encoding='utf-8') as fh:
            m = re.search(r'^id:\s*(\w+)', fh.read(), re.M)
        if m and m.group(1) not in NO_SON_NOMBRES:
            nombres.add(m.group(1).capitalize())
    return nombres


def distancia(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def sin_comentarios(texto):
    """Quita <!-- ... --> conservando los saltos de línea (para no mover los números de línea)."""
    return re.sub(r'<!--.*?-->', lambda m: '\n' * m.group(0).count('\n'), texto, flags=re.S)


def sin_macros(texto):
    """Quita las macros (también las de varias líneas) conservando los saltos de línea."""
    out, i, n = [], 0, len(texto)
    while i < n:
        m = re.compile(r'\([\w-]+:').match(texto, i)
        if not m:
            out.append(texto[i])
            i += 1
            continue
        depth, j, en_cadena = 0, i, False
        while j < n:
            c = texto[j]
            if c == '"':
                en_cadena = not en_cadena
            elif not en_cadena:
                depth += (c == '(') - (c == ')')
                if depth == 0:
                    break
            if c == '\n':
                out.append('\n')
            j += 1
        i = j + 1
    return ''.join(out)


def prosa_lineas(texto):
    """Texto del jugador, línea a línea (mismo número de líneas que `texto`)."""
    t = sin_macros(HABLANTE_RE.sub('', texto))
    lineas = [prosa(l) for l in t.split('\n')]
    if len(lineas) != texto.count('\n') + 1:
        lineas = [prosa(HABLANTE_RE.sub('', l)) for l in texto.split('\n')]
    return lineas


def prosa(linea):
    """Texto leído por el jugador, aproximado: sin macros, etiquetas HTML ni marcas de énfasis."""
    linea = re.sub(r'\[\[([^\]|>]*?)(?:\||->)[^\]]*\]\]', r'\1', linea)
    linea = re.sub(r'\[\[(.*?)\]\]', r'\1', linea)
    linea = re.sub(r'\([\w-]+:[^()]*(?:\([^()]*\)[^()]*)*\)', '', linea)
    linea = re.sub(r'<[^>]+>', '', linea)
    linea = linea.replace('//', '').replace("''", '').replace('**', '')
    return re.sub(r'[\[\]]', '', linea)


# ------------------------------------------------------------------ comprobaciones
def revisar(texto, nombre_canon=None, ortografia=None):
    """Devuelve [(nivel, línea, mensaje)] para un fragmento de texto."""
    hallazgos = []

    def add(nivel, n, msg):
        hallazgos.append((nivel, n, msg))

    nombre_canon = nombre_canon if nombre_canon is not None else nombres_canon()
    if texto.count('<!--') > texto.count('-->'):
        add(BLOQUEA, 0, 'comentario «<!--» sin cerrar')
    limpio = sin_comentarios(texto)
    for a, b, nom in (('[', ']', 'corchetes'), ('(', ')', 'paréntesis')):
        if limpio.count(a) != limpio.count(b):
            add(BLOQUEA, 0, f'{nom} sin pareja: {limpio.count(a)} «{a}» y {limpio.count(b)} «{b}»')

    lineas = limpio.split('\n')
    pros = prosa_lineas(limpio)
    for n, linea in enumerate(lineas, 1):
        if not linea.strip():
            continue
        p = pros[n - 1]
        if re.search(r'\S {2,}\S', p.strip()):
            add(AVISO, n, 'doble espacio')
        if re.search(r'\s[,;:.!?»]', p) and not re.search(r'\s\.\.\.|\s…', p):
            add(AVISO, n, 'espacio antes de un signo de puntuación')
        m = re.search(r'[,;:][^\s\d"”»)\]]', p)
        if m and not re.search(r'\d[,.:]\d', p):
            add(AVISO, n, f'falta espacio tras «{m.group(0)[0]}»')
        m = re.search(r'[a-záéíóúñ][.!?][A-ZÁÉÍÓÚÑ¿¡]', p)
        if m:
            add(AVISO, n, f'falta espacio tras el punto: «{m.group(0)}»')
        if p.count('¿') != p.count('?'):
            add(AVISO, n, 'signos ¿ ? sin pareja')
        if p.count('¡') != p.count('!'):
            add(AVISO, n, 'signos ¡ ! sin pareja')
        if p.count('“') != p.count('”') or p.count('«') != p.count('»'):
            add(AVISO, n, 'comillas sin pareja')
        if '"' in p:
            add(AVISO, n, 'comillas rectas «"» en el texto (el proyecto usa “ ” y rayas)')
        m = re.search(r'\b(\w{2,})\s+\1\b', p, re.I)
        if m:
            add(AVISO, n, f'palabra repetida seguida: «{m.group(0)}»')
        if re.match(r'\s*[-–]\s*\S', p):
            add(AVISO, n, 'diálogo con guion «-» o «–»: usa la raya larga «—»')
        if linea.count('//') % 2:
            add(AVISO, n, 'cursiva «//» sin cerrar en la línea')
        # Hablantes
        for color, etiqueta in HABLANTE_RE.findall(linea):
            quien = etiqueta.lower()
            esperado = next((c for patron, c in HABLANTES if re.search(patron, quien)), None)
            if esperado and color != esperado:
                add(AVISO, n, f'hablante «{etiqueta.strip()}» con color {color} (el canon de estilo usa {esperado})')
            resto = linea.split(']', 1)[1] if ']' in linea else ''
            # Se admite una acotación entre la etiqueta y la raya: «[Samantha] (nerviosa): —...»
            antes_raya = resto.split('—', 1)[0]
            if ':' not in etiqueta and ':' not in antes_raya:
                add(AVISO, n, f'etiqueta de hablante sin dos puntos: «[{etiqueta.strip()}]»')
            if resto.strip() and not re.match(r'\s*(\([^)]*\))?\s*:?\s*—', resto):
                add(AVISO, n, 'tras la etiqueta del hablante falta la raya larga «—»')
        # Nombres de canon
        for palabra in re.findall(r'[A-Za-zÁÉÍÓÚáéíóúñÑ]{5,}', p):
            if palabra in nombre_canon:
                continue
            for canon in nombre_canon:
                if len(canon) >= 7 and palabra.lower() != canon.lower() and distancia(palabra.lower(), canon.lower()) <= 2 \
                        and palabra[0].isupper():
                    add(AVISO, n, f'«{palabra}» se parece al nombre de canon «{canon}»')
                    break
            else:
                if palabra.capitalize() in nombre_canon and palabra != palabra.capitalize() and not palabra.isupper():
                    add(AVISO, n, f'nombre de canon en minúscula: «{palabra}»')

    # Por párrafo (bloques separados por líneas vacías)
    parrafo, inicio = [], 1
    bloques = []
    for n, linea in enumerate(lineas, 1):
        if linea.strip():
            if not parrafo:
                inicio = n
            parrafo.append(pros[n - 1])
        elif parrafo:
            bloques.append((inicio, ' '.join(parrafo)))
            parrafo = []
    if parrafo:
        bloques.append((inicio, ' '.join(parrafo)))
    for n, par in bloques:
        mentes = re.findall(r'\b\w{4,}mente\b', par, re.I)
        if len(mentes) >= 3:
            add(AVISO, n, f'adverbios en -mente encadenados: {", ".join(mentes)}')
        compar = len(re.findall(r'\bcomo (?:si|un|una|el|la|los|las)\b', par, re.I))
        if compar >= 3:
            add(AVISO, n, f'{compar} comparaciones en un párrafo (la guía de estilo admite una; se avisa desde tres)')
    todo = ' '.join(b for _, b in bloques)
    for patron in COMODIN:
        veces = len(re.findall(rf'\b{patron}\b', todo, re.I))
        if veces >= 2:
            add(AVISO, 0, f'palabra comodín repetida: «{re.search(patron, todo, re.I).group(0)}» aparece {veces} veces')

    if ortografia is not None:
        propias = ortografia
        for n, linea in enumerate(lineas, 1):
            desconocidas = propias(pros[n - 1])
            if desconocidas:
                add(AVISO, n, f'ortografía: palabras desconocidas: {", ".join(sorted(set(desconocidas)))}')
    return sorted(hallazgos, key=lambda h: (h[1], h[0]))


def firmas(texto):
    """Enlaces y macros del texto (lo que cambia el comportamiento del juego)."""
    limpio = sin_comentarios(texto)
    return sorted(re.findall(r'\[\[.*?\]\]', limpio) + re.findall(r'\([\w-]+:[^()]*(?:\([^()]*\)[^()]*)*\)', limpio))


def dialogos(texto):
    return {re.sub(r'\s+', ' ', l.strip()) for l in sin_comentarios(texto).splitlines() if HABLANTE_RE.search(l)}


def palabras(texto):
    return len(re.findall(r'\w+', prosa(sin_comentarios(texto))))


def comparar_con_base(base, enriquecida):
    """Comprobaciones de «Narración enriquecida» frente a «Narración» (la base del autor)."""
    h = []
    fb, fe = firmas(base), firmas(enriquecida)
    for f in sorted(set(fb) - set(fe)):
        h.append((BLOQUEA, 0, f'la narración enriquecida pierde un enlace/macro de la base: {f}'))
    for f in sorted(set(fe) - set(fb)):
        h.append((BLOQUEA, 0, f'la narración enriquecida añade un enlace/macro que no está en la base: {f}'))
    pb, pe = palabras(base), palabras(enriquecida)
    if pb and abs(pe - pb) / pb > 0.20:
        h.append((AVISO, 0, f'longitud fuera de ±20 %: base {pb} palabras, enriquecida {pe} ({(pe - pb) / pb:+.0%})'))
    for d in sorted(dialogos(base) - dialogos(enriquecida)):
        h.append((AVISO, 0, f'diálogo de la base cambiado o ausente: {d[:70]}'))
    return h


def semaforo(hallazgos):
    niveles = {h[0] for h in hallazgos}
    return BLOQUEA if BLOQUEA in niveles else AVISO if AVISO in niveles else OK


# ------------------------------------------------------------------ entrada
def unidades(ruta):
    """[(nombre, texto, texto_base|None)] a revisar."""
    if os.path.isdir(ruta):
        out = []
        for f in sorted(glob.glob(os.path.join(ruta, '**', '*.twee'), recursive=True)):
            out += unidades(f)
        return out
    with open(ruta, encoding='utf-8') as fh:
        texto = fh.read()
    if ruta.endswith('.twee'):
        pasajes, _, _ = lt.parse(ruta)[0:3]
        return [(f'{os.path.basename(ruta)}::{n}', p['text'], None) for n, p in pasajes.items()
                if n not in ('StoryTitle', 'StoryData') and 'startup' not in p['tags']]
    if ruta.endswith('.md'):
        meta, cuerpo = cf.partir(texto)
        if meta is not None:
            sec = cf.secciones(cuerpo.replace('<!--', '<!--'))
            enr = sec.get('narracion enriquecida', '')
            if not enr.strip():
                return [(os.path.basename(ruta) + ' (sin «Narración enriquecida»; se revisa «Narración»)',
                         sec.get('narracion', ''), None)]
            return [(os.path.basename(ruta), enr, sec.get('narracion', ''))]
    return [(os.path.basename(ruta), texto, None)]


PRUEBA_FLEXIONES = ['había', 'padres', 'dijo']  # si falta alguna, el diccionario es solo de lemas (T-114)
OMITIDA_SIN_PAQUETE = 'ORTOGRAFÍA OMITIDA: falta el diccionario (pip install "pyspellchecker<0.8").'
OMITIDA_LEMAS = ('ORTOGRAFÍA OMITIDA: pyspellchecker ≥ 0.8 trae un diccionario español sin formas flexionadas '
                 '(marcaría «padres» o «había»); instala "pyspellchecker<0.8".')


def corrector_ortografia(clase=None):
    """Devuelve (corrector, None) o (None, motivo por el que se omite). `clase` sustituye a SpellChecker en las pruebas."""
    if clase is None:
        try:
            from spellchecker import SpellChecker as clase
        except ImportError:
            return None, OMITIDA_SIN_PAQUETE
    sc = clase(language='es')
    if sc.unknown(PRUEBA_FLEXIONES):
        return None, OMITIDA_LEMAS
    propias = os.path.join(ROOT, 'tools', 'diccionario-proyecto.txt')
    if os.path.exists(propias):
        with open(propias, encoding='utf-8') as fh:
            sc.word_frequency.load_words([l.strip().lower() for l in fh if l.strip()])
    canon = {n.lower() for n in nombres_canon()}
    return (lambda frase: [w for w in sc.unknown(re.findall(r'[a-záéíóúñü]+', frase.lower()))
                           if w not in canon and len(w) > 2]), None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('rutas', nargs='+')
    ap.add_argument('--ortografia', action='store_true')
    ap.add_argument('--solo-resumen', action='store_true', help='solo el semáforo de cada unidad')
    a = ap.parse_args()
    ortografia = None
    if a.ortografia:
        ortografia, motivo = corrector_ortografia()
        if ortografia is None:
            print(motivo + '\n')
    canon = nombres_canon()
    peor, contadores = OK, {OK: 0, AVISO: 0, BLOQUEA: 0}
    for ruta in a.rutas:
        for nombre, texto, base in unidades(ruta):
            h = revisar(texto, canon, ortografia)
            if base is not None:
                h += comparar_con_base(base, texto)
            estado = semaforo(h)
            contadores[estado] += 1
            if estado == OK and a.solo_resumen:
                continue
            print(f'[{estado}] {nombre}')
            if not a.solo_resumen:
                for nivel, n, msg in h:
                    print(f'    {nivel:<7} {"línea " + str(n) if n else "general":<10} {msg}')
            peor = BLOQUEA if BLOQUEA in (peor, estado) else AVISO if AVISO in (peor, estado) else OK
    print(f'\nResumen: {contadores[OK]} OK · {contadores[AVISO]} con avisos · {contadores[BLOQUEA]} que bloquean'
          '   (tiempo verbal: no comprobado, pendiente de P-03)')
    return 1 if peor == BLOQUEA else 0


if __name__ == '__main__':
    sys.exit(main())
