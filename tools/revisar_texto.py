#!/usr/bin/env python3
"""Revisión mecánica de texto narrativo (sin IA) con informe en semáforo OK / AVISO / BLOQUEA.

Uso:
  python3 tools/revisar_texto.py diseno/cap3/fichas/hall.md       # revisa «Narración enriquecida» y la compara con «Narración»
  python3 tools/revisar_texto.py "Capitulo 2/fuente"              # revisa cada pasaje de los .twee
  python3 tools/revisar_texto.py texto.txt
  python3 tools/revisar_texto.py ficha.md --ortografia            # además, ortografía si hay diccionario (ver abajo)
  python3 tools/revisar_texto.py "Capitulo 2/fuente" --tiempo-verbal   # además, narración en pasado (ver abajo)

BLOQUEA (el código de salida es 1; rompe el juego):
  corchetes [ ] o paréntesis ( ) sin pareja, «<!--» sin cerrar, enlaces o macros distintos entre
  «Narración» y «Narración enriquecida».
AVISO (nunca bloquea; lo decide el autor):
  espaciado y puntuación (doble espacio, espacio antes de coma, falta de espacio tras signo),
  ¿? ¡! y comillas sin pareja, palabra repetida seguida, formato de diálogo (raya, color del
  hablante según bible/estilo.md), comillas rectas, palabras comodín, adverbios en -mente
  encadenados, más de una comparación por párrafo, nombres de canon mal escritos,
  longitud fuera de ±20 % de «Narración», diálogos cambiados respecto a «Narración», y maquetación
  (líneas vacías entre narración, diálogo y opciones: bible/estilo.md, «Maquetación»; tools/maquetar_texto.py).
  No avisan (T-185): la etiqueta `[Mujer]` sin dos puntos (bible/estilo.md, «Diálogo»), y estas formas de
  diseno/_plantilla.md: la condición en cursiva «*Con Cheshire:* …», el enlace «- «Texto»: …» y una celda
  que parece macro, como «(sube: sí)» (el doble espacio solo se avisa si está escrito en la línea).
Ortografía (opcional, --ortografia; T-056, docs/informes/T-009-revision-texto.md §1): Hunspell es_ES con
`spylls` (pip install spylls; apt-get install hunspell-es, o la ruta del .dic/.aff en HUNSPELL_ES sin
extensión) y `tools/diccionario-proyecto.txt` (una palabra por línea; «#» para comentarios). Acepta los
pronombres pegados (comprenderla, dejémoslo) cuando la raíz es palabra y la tilde es la que toca, y salta
nombres de canon y variables impresas ($codigo_final). No ve las erratas que forman otra palabra válida
(«mi» por «mí», «centro» por «centró»): esas las revisa quien lee.
Tiempo verbal (opcional, --tiempo-verbal; EST-01, informe de T-009 §2): spaCy con `es_core_news_sm`.
Cuenta los verbos en indicativo de la narración (sin líneas de hablante, sin las que empiezan por raya y
sin lo que va entre «»): AVISO si hay 3 o más en pasado y son más del 60 %. No se aplica a documentos ni
recuerdos: pasajes `_frag/verdad/…`, pasajes con la etiqueta `documento` o `recuerdo` y fichas con
`capitulo: verdad`.
Las dos son solo AVISO. Si falta el paquete, el diccionario o el modelo, se dice y se omite la regla.
"""
import argparse
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_ficha as cf  # noqa: E402
import lint_twee as lt  # noqa: E402
import maquetar_texto as mq  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OK, AVISO, BLOQUEA = 'OK', 'AVISO', 'BLOQUEA'

# Colores admitidos por hablante (bible/estilo.md). La primera que encaja manda: «Chica pelirroja» antes que «chica».
# Samantha va en ocre #7a5c00 sobre el papel de los fragmentos de la Verdad (el amarillo no se lee allí).
HABLANTES = [(r'pelirroja|valerie', ('#ff69b4',)), (r'deportista|derek', ('green',)), (r'chico|justin', ('#c0803a',)),
             (r'cajera|recepcionista', ('grey',)), (r'mujer', ('#cece3b',)), (r'samantha', ('yellow', '#7a5c00')),
             (r'cheshire|chica', ('purple',)), (r'hartmann|voz', ('navy',)), (r'marta|enfermera', ('red',))]
COMODIN = [r'extra[ñn]\w*', r'inquietante\w*', r'de repente', r'de pronto', r'misterios[oa]\w*']
EXTRAS_CANON = ['Sam', 'Samuel', 'Blackwood']
NO_SON_NOMBRES = {'mujer'}  # ids de bible/personajes que son nombres comunes
# Etiquetas que bible/estilo.md («Diálogo») escribe sin dos puntos, como los caps. 2-3: `(text-colour:#cece3b)[Mujer]` (T-185).
SIN_DOS_PUNTOS = {'mujer'}
# Enlace de la plantilla de fichas (diseno/_plantilla.md): `- «Hacer cola»: solo si …`. No es un diálogo con guion (T-185).
ENLACE_FICHA_RE = re.compile(r'\s*[-–]\s*«[^»]*»\s*:')
HABLANTE_RE = re.compile(r'\(text-colour:\s*(#?\w+)\)\[([^\]]*)\]')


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
        # Solo si el doble espacio está en la línea escrita: quitar una macro también deja dos espacios,
        # p. ej. la celda «(sube: sí)» de una tabla de ficha (T-185).
        if re.search(r'\S {2,}\S', p.strip()) and re.search(r'\S {2,}\S', linea.strip()):
            add(AVISO, n, 'doble espacio')
        if re.search(r'\s[,;:.!?»]', p) and not re.search(r'\s\.\.\.|\s…', p):
            add(AVISO, n, 'espacio antes de un signo de puntuación')
        # Tras el signo puede cerrarse un énfasis: la condición en cursiva de las fichas, «*Con Cheshire:* …» (T-185).
        m = re.search(r'[,;:][^\s\d"”»)\]*]', p)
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
        if re.match(r'\s*[-–]\s*\S', p) and not ENLACE_FICHA_RE.match(p):
            add(AVISO, n, 'diálogo con guion «-» o «–»: usa la raya larga «—»')
        if linea.count('//') % 2:
            add(AVISO, n, 'cursiva «//» sin cerrar en la línea')
        # Hablantes
        for color, etiqueta in HABLANTE_RE.findall(linea):
            quien = etiqueta.lower()
            esperado = next((c for patron, c in HABLANTES if re.search(patron, quien)), None)
            if esperado and color.lower() not in esperado:
                add(AVISO, n, f'hablante «{etiqueta.strip()}» con color {color} (el canon de estilo usa {" o ".join(esperado)})')
            resto = linea.split(']', 1)[1] if ']' in linea else ''
            # Se admite una acotación entre la etiqueta y la raya: «[Samantha] (nerviosa): —...»
            antes_raya = resto.split('—', 1)[0]
            if ':' not in etiqueta and ':' not in antes_raya and quien.strip() not in SIN_DOS_PUNTOS:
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

    # Maquetación (bible/estilo.md, «Maquetación», T-142): líneas vacías entre narración, diálogo y opciones.
    for n, _, _, msg, _ in mq.problemas(texto.split('\n**Enlaces**')[0]):
        add(AVISO, n, f'maquetación: {msg} (bible/estilo.md, «Maquetación»; tools/maquetar_texto.py --aplicar)')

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
def unidades_con_meta(ruta):
    """[(nombre, texto, texto_base|None, meta)] a revisar; meta: nombre del pasaje, etiquetas o capítulo de la ficha."""
    if os.path.isdir(ruta):
        out = []
        for f in sorted(glob.glob(os.path.join(ruta, '**', '*.twee'), recursive=True)):
            out += unidades_con_meta(f)
        return out
    with open(ruta, encoding='utf-8') as fh:
        texto = fh.read()
    if ruta.endswith('.twee'):
        pasajes, _, _ = lt.parse(ruta)[0:3]
        return [(f'{os.path.basename(ruta)}::{n}', p['text'], None, {'nombre': n, 'etiquetas': p['tags']})
                for n, p in pasajes.items()
                if n not in ('StoryTitle', 'StoryData') and not {'startup', 'stylesheet', 'script'} & set(p['tags'])]
    if ruta.endswith('.md'):
        meta, cuerpo = cf.partir(texto)
        if meta is not None:
            info = {'capitulo': str(meta.get('capitulo', '')), 'nombre': str(meta.get('pasaje') or '')}
            sec = cf.secciones(cuerpo.replace('<!--', '<!--'))
            enr = sec.get('narracion enriquecida', '')
            if not enr.strip():
                return [(os.path.basename(ruta) + ' (sin «Narración enriquecida»; se revisa «Narración»)',
                         sec.get('narracion', ''), None, info)]
            return [(os.path.basename(ruta), enr, sec.get('narracion', ''), info)]
    return [(os.path.basename(ruta), texto, None, {})]


def unidades(ruta):
    """[(nombre, texto, texto_base|None)] a revisar."""
    return [u[:3] for u in unidades_con_meta(ruta)]


# ------------------------------------------------------------------ ortografía (Hunspell)
PRONOMBRES = ('nos', 'los', 'las', 'les', 'me', 'te', 'se', 'lo', 'la', 'le', 'os')
SIN_TILDE = str.maketrans('áéíóú', 'aeiou')
VOCALES = re.compile(r'[aeiouáéíóúü]+')
DICCIONARIO_PROYECTO = os.path.join(ROOT, 'tools', 'diccionario-proyecto.txt')
OMITIDA_SIN_SPYLLS = 'ORTOGRAFÍA OMITIDA: falta spylls (pip install spylls).'
OMITIDA_SIN_DICCIONARIO = ('ORTOGRAFÍA OMITIDA: falta el diccionario Hunspell es_ES (apt-get install hunspell-es, '
                           'o HUNSPELL_ES=<ruta sin .dic/.aff>).')
RUTAS_HUNSPELL = ['/usr/share/hunspell/es_ES', '/usr/share/myspell/dicts/es_ES', '/usr/share/myspell/es_ES']


def palabras_proyecto(ruta=DICCIONARIO_PROYECTO):
    if not os.path.exists(ruta):
        return set()
    with open(ruta, encoding='utf-8') as fh:
        return {l.split('#', 1)[0].strip().lower() for l in fh if l.split('#', 1)[0].strip()}


def con_pronombres(palabra, conoce):
    """¿Es `palabra` una forma con pronombres pegados (uno o dos) sobre una raíz válida, con la tilde que toca?"""
    tiene_tilde = palabra != palabra.translate(SIN_TILDE)
    raiz, n = palabra, 0
    while n < 2:
        p = next((p for p in PRONOMBRES if raiz.endswith(p) and len(raiz) > len(p) + 1), None)
        if p is None:
            return False
        raiz, n = raiz[:-len(p)], n + 1
        for cand in {raiz, raiz.translate(SIN_TILDE)}:
            if not conoce(cand):
                continue
            if cand != cand.translate(SIN_TILDE):  # la raíz ya lleva tilde propia (dé, está): se conserva
                return True
            # Sin tilde propia: las agudas (infinitivos, monosílabos) la necesitan con dos pronombres
            # (dármelo); las llanas (gerundios, imperativos) con uno (preguntándose, dejémoslo).
            aguda = cand.endswith(('r', 'd')) or len(VOCALES.findall(cand)) == 1
            return tiene_tilde == (n >= 2 if aguda else True)
    return False


def corrector_ortografia(diccionario=None, propias=None):
    """Devuelve (corrector, None) o (None, motivo). `diccionario` (con .lookup) sustituye a Hunspell en las pruebas."""
    if diccionario is None:
        try:
            from spylls.hunspell import Dictionary
        except ImportError:
            return None, OMITIDA_SIN_SPYLLS
        rutas = [os.environ['HUNSPELL_ES']] if os.environ.get('HUNSPELL_ES') else RUTAS_HUNSPELL
        ruta = next((r for r in rutas if os.path.exists(r + '.dic') and os.path.exists(r + '.aff')), None)
        if ruta is None:
            return None, OMITIDA_SIN_DICCIONARIO
        diccionario = Dictionary.from_files(ruta)
    propias = palabras_proyecto() if propias is None else propias
    canon = {n.lower() for n in nombres_canon()}
    cache = {}

    def conoce(w):
        if w not in cache:
            cache[w] = w in propias or w in canon or bool(diccionario.lookup(w))
        return cache[w]

    def desconocidas(frase):
        frase = re.sub(r'`[^`]*`', ' ', frase)  # código entre comillas invertidas (claves y rutas de las fichas)
        frase = re.sub(r'[$_][\w\']+(?:\'s\s+\w+)*', ' ', frase)  # variables impresas: $codigo_final, _x
        out = []
        for w in re.findall(r'[A-Za-zÁÉÍÓÚáéíóúÑñÜü]+', frase):
            if len(w) < 3 or w.isupper():  # siglas y rótulos (UNKNOWN, GAME OVER)
                continue
            for v in (w, w.lower(), w.capitalize()):
                if conoce(v):
                    break
            else:
                if not con_pronombres(w.lower(), conoce):
                    out.append(w)
        return out
    return desconocidas, None


# ------------------------------------------------------------------ tiempo verbal (spaCy)
OMITIDO_SIN_SPACY = ('TIEMPO VERBAL OMITIDO: falta spaCy o su modelo (pip install spacy y el modelo es_core_news_sm 3.8.0, '
                     'ver docs/informes/T-009-revision-texto.md §5).')
UMBRAL_PASADO, MINIMO_PASADO = 0.60, 3
ETIQUETAS_DOCUMENTO = {'documento', 'recuerdo'}


def narracion(texto):
    """Solo la narración: sin comentarios, macros, líneas de hablante, líneas que empiezan por raya ni «…»."""
    out = []
    for linea in sin_comentarios(texto).split('\n'):
        if HABLANTE_RE.search(linea):
            continue
        p = re.sub(r'`[^`]*`', ' ', prosa(linea)).strip()
        if not p or p.startswith(('—', '-', '–')):
            continue
        out.append(re.sub(r'«[^»]*»', ' ', p))
    return '\n'.join(out)


def analizador_tiempo(nlp=None):
    """Devuelve (cuenta(texto) -> (pasado, presente), None) o (None, motivo)."""
    if nlp is None:
        try:
            import spacy
            nlp = spacy.load('es_core_news_sm')
        except (ImportError, OSError):
            return None, OMITIDO_SIN_SPACY

    def cuenta(texto):
        pasado = presente = 0
        for tok in nlp(narracion(texto)):
            if tok.pos_ not in ('VERB', 'AUX') or 'Ind' not in tok.morph.get('Mood'):
                continue
            tiempo = tok.morph.get('Tense')
            if 'Pres' in tiempo:
                presente += 1
            elif 'Past' in tiempo or 'Imp' in tiempo:
                pasado += 1
        return pasado, presente
    return cuenta, None


def aviso_tiempo(cuenta, texto):
    pasado, presente = cuenta(texto)
    total = pasado + presente
    if pasado >= MINIMO_PASADO and pasado / total > UMBRAL_PASADO:
        return [(AVISO, 0, f'narración en pasado: {pasado} de {total} verbos en indicativo ({pasado / total:.0%}); '
                           'EST-01 pide presente salvo en documentos y recuerdos (etiqueta `documento` o `recuerdo`)')]
    return []


def es_documento(meta):
    return meta.get('nombre', '').startswith('_frag/verdad/') or bool(ETIQUETAS_DOCUMENTO & set(meta.get('etiquetas', []))) \
        or meta.get('capitulo') == 'verdad'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('rutas', nargs='+')
    ap.add_argument('--ortografia', action='store_true')
    ap.add_argument('--tiempo-verbal', action='store_true', help='avisa de la narración en pasado (EST-01)')
    ap.add_argument('--solo-resumen', action='store_true', help='solo el semáforo de cada unidad')
    a = ap.parse_args()
    ortografia = None
    if a.ortografia:
        ortografia, motivo = corrector_ortografia()
        if ortografia is None:
            print(motivo + '\n')
    tiempo = None
    if a.tiempo_verbal:
        tiempo, motivo = analizador_tiempo()
        if tiempo is None:
            print(motivo + '\n')
    canon = nombres_canon()
    peor, contadores = OK, {OK: 0, AVISO: 0, BLOQUEA: 0}
    for ruta in a.rutas:
        for nombre, texto, base, meta in unidades_con_meta(ruta):
            h = revisar(texto, canon, ortografia)
            if tiempo is not None and not es_documento(meta):
                h += aviso_tiempo(tiempo, texto)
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
          + ('' if tiempo is not None else '   (tiempo verbal: no comprobado; --tiempo-verbal)'))
    return 1 if peor == BLOQUEA else 0


if __name__ == '__main__':
    sys.exit(main())
