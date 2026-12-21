#!/usr/bin/env python3
"""Comprueba que el pasaje implementado en `fuente/` coincide con la «Narración enriquecida» de su ficha.

Uso:
  python3 tools/comprobar_pasaje.py diseno                       # todas las fichas implementadas/verificadas
  python3 tools/comprobar_pasaje.py diseno/cap3/fichas/hall.md   # una ficha
  python3 tools/comprobar_pasaje.py --formas diseno/cap3/fichas/hall.md   # cómo se tratará cada línea (T-130)

Con --formas no hace falta el pasaje ni que la ficha esté implementada: dice, línea a línea, qué se exigirá en el
pasaje («texto», «enlace», «celda», «cita») y qué no («etiqueta», «tabla»), y avisa de las líneas que parecen
descripción pero se exigirían como texto. Las formas admitidas están en `diseno/_plantilla.md`.

Solo se comprueban las fichas en estado `implementada` o `verificada` (las demás se saltan).
Cada una debe tener `pasaje: <nombre exacto del pasaje>`; el pasaje se busca en `Capitulo N/fuente/`, o en
`shared/verdad/` si la ficha es de un fragmento de la Verdad (`capitulo: verdad`, `diseno/verdad/`, docs/VERDAD.md), o en
`shared/comun/` si es texto común (`capitulo: comun`, `diseno/comun/`, docs/JUEGO.md), o en `shared/aviso/` si es el
aviso de contenido (`capitulo: aviso`, ficha en `diseno/comun/`).
En un capítulo, un `(display: "X")` literal a un pasaje de `shared/comun/` cuenta como si su texto estuviera escrito en
el pasaje (T-191): así el texto común a varios capítulos (p. ej. Recapitulación) vive una vez y cada capítulo lo compara
con su ficha.
Primero se comparan el texto y el markup completos, línea a línea. No cuentan: los comentarios `<!-- ... -->`
(cabecera «lee/escribe», marca final), los espacios al final de línea ni las líneas vacías del
principio y del final. Sí cuentan las palabras, las líneas vacías interiores y los saltos de párrafo.

Si no coinciden, se comprueba **por líneas** (T-005), quitando de los dos el markup de Harlowe (macros, corchetes, llaves,
«\\» de continuación, las comillas invertidas de verbatim con que se escapan los corchetes de una acotación, T-176), las etiquetas HTML y el «> » de las citas de la ficha (Harlowe 3.3.9 no tiene cita: en el pasaje
van en <blockquote>). Sale «OK (por líneas)».
  - Ficha con el pasaje literal: el texto y los saltos de párrafo tienen que ser los mismos y en el mismo orden; solo se
    perdonan las líneas que son únicamente markup (el enlace de enviar de Recapitulación que pide el contrato, la guarda
    de Hall).
  - Ficha por bloques («**Bloque A. …**», «*Si …:*», «**Enlace:** «…»»), con una tabla o que solo describe («Sin texto
    visible…», líneas con `código`): cada línea de texto tiene que estar en el pasaje, sin contar las etiquetas (líneas
    que empiezan por «**») ni las descripciones (líneas con `código`); los textos «…» de las líneas «**Enlace…**», el
    primer «…» de las listas de enlaces («- «Hacer cola»: solo si…»), el texto «…» de una línea sangrada bajo ellas
    («  Puente (los dos casos): «…»») y las celdas de la tabla (menos la primera columna)
    también. Las listas numeradas («1. Si Cheshire esperaba…») son descripción; de «*Con la mujer:* —No…» solo cuenta el
    texto tras la condición, y una línea con una nota final entre paréntesis («FIN CAPÍTULO 3 (con el formato…)») vale
    si en el pasaje está lo de antes del paréntesis.
Código de salida 0 = coinciden; 1 = diferencias.
"""
import argparse
import difflib
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_ficha as cf  # noqa: E402
import lint_twee as lt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESTADOS_IMPLEMENTADOS = ('implementada', 'verificada')


def normalizar(texto):
    texto = re.sub(r'<!--.*?-->', '', texto, flags=re.S)
    lineas = [l.rstrip() for l in texto.replace('\r\n', '\n').split('\n')]
    return '\n'.join(lineas).strip('\n')


def quitar_macros(linea):
    """Quita las llamadas a macros de Harlowe `(nombre: ...)` (con paréntesis anidados) y deja el resto."""
    out, i = [], 0
    while i < len(linea):
        m = re.match(r'\([a-z][a-z0-9-]*:', linea[i:], re.I)
        if not m:
            out.append(linea[i])
            i += 1
            continue
        nivel, j = 0, i
        while j < len(linea):
            nivel += {'(': 1, ')': -1}.get(linea[j], 0)
            j += 1
            if nivel == 0:
                break
        i = j
    return ''.join(out)


# Etiquetas y descripciones de una ficha por bloques (no son texto del pasaje): líneas que empiezan por «**», listas de
# enlaces «- «…»», condiciones en cursiva «*Si …:*», «Sin texto…» y cualquier línea con `código` (el texto narrativo
# nunca lleva comillas invertidas).
ETIQUETA = re.compile(r'^(\*\*.*|- «[^»]+».*|\*[^*].*:\*|Sin texto (visible|propio)\b.*|.*`.*|\d+\. .*)$')
# Condición en cursiva seguida del texto en la misma línea («*Con la mujer:* —No…», escalera-susto, T-126): solo cuenta
# el texto.
CONDICION_EN_LINEA = re.compile(r'^\*[^*]+:\*\s+(?=\S)')
# Nota final entre paréntesis sobre cómo se ve una línea («FIN CAPÍTULO 3 (con el formato de título…)», epilogo, T-126):
# si falta la línea entera, basta con que esté lo de antes del paréntesis.
NOTA_FINAL = re.compile(r'^(.*\S) \([^()]*\)$')
# Texto citado en una línea sangrada bajo un elemento de una lista de enlaces («  Puente (los dos casos): «—¡Espera!…»»,
# 207-cheshire, T-125): la etiqueta no es texto del pasaje, lo citado sí.
VERBATIM_CORCHETES = re.compile(r'`(\[[^\]`]*\])`')   # Harlowe: `[…]` muestra los corchetes (docs/HARLOWE-TRAMPAS.md)
CITA_SANGRADA = re.compile(r'^\s+[^«`]+:\s*«(.+)»\s*$')


# Líneas que se exigirían como texto del pasaje pero parecen descripción (T-130): formas que el comparador no conoce.
FORMAS_DUDOSAS = [
    ('viñeta que no es un enlace «…»', re.compile(r'^[-*•] (?!«)')),
    ('título Markdown', re.compile(r'^#{1,6} ')),
    ('flecha de destino', re.compile(r'→')),
    ('condición sin cursiva', re.compile(r'^(Si|Con|Sin|Cuando)\b.{0,50}:$')),
    ('nota entre corchetes', re.compile(r'^\[[^\]]*\]$')),
]


def clasificar(enriquecida):
    """[(forma, línea)] de una «Narración enriquecida»: cómo la tratará la comparación por líneas."""
    salida = []
    bloques = por_bloques(enriquecida)
    for linea in enriquecida.split('\n'):
        s = linea.strip()
        if not s:
            forma = 'vacía'
        elif not bloques:
            forma = 'texto'
        elif CITA_SANGRADA.match(linea):
            forma = 'cita'
        elif re.match(r'^\|[\s|:-]+\|$', s) or s.startswith('|'):
            forma = 'tabla' if re.match(r'^\|[\s|:-]+\|$', s) else 'celda'
        elif re.match(r'^\*\*Enlaces?\b', s) or re.match(r'^- «[^»]+»', s):
            forma = 'enlace'
        elif ETIQUETA.match(CONDICION_EN_LINEA.sub('', s)):
            forma = 'etiqueta'
        elif linea[:1].isspace():
            forma = 'texto sangrado'
        else:
            forma = 'texto'
        salida.append((forma, linea))
    return salida


def formas_dudosas(enriquecida):
    """Avisos de las líneas de una ficha por bloques que se exigirían como texto y parecen descripción."""
    avisos = []
    for forma, linea in clasificar(enriquecida):
        if forma == 'texto sangrado':
            avisos.append(f'línea sangrada sin «…» (se exigiría entera): {linea.strip()[:80]}')
        elif forma == 'texto':
            s = CONDICION_EN_LINEA.sub('', linea.strip())
            avisos += [f'{nombre} (se exigiría como texto): {s[:80]}' for nombre, rx in FORMAS_DUDOSAS if rx.search(s)]
    return avisos


def lineas_de_texto(texto):
    """Líneas con texto (sin markup de Harlowe ni etiquetas de bloque), con los espacios colapsados."""
    texto = re.sub(r'<!--.*?-->', '', texto, flags=re.S)
    salida = []
    for linea in texto.split('\n'):
        linea = VERBATIM_CORCHETES.sub(r'\1', linea)   # `[acotación]` del pasaje = [acotación] de la ficha (T-176)
        cita = CITA_SANGRADA.match(linea)
        linea = cita.group(1).strip() if cita else linea.strip()
        linea = CONDICION_EN_LINEA.sub('', linea)
        if not linea or ETIQUETA.match(linea) or linea.startswith('|'):
            continue
        linea = quitar_macros(re.sub(r'^> ', '', linea))   # «> »: cita de la ficha (en el pasaje, <blockquote>)
        linea = re.sub(r'<[^>]+>|[\[\]{}]|\\$', ' ', linea)   # etiquetas HTML (<br>, <blockquote>, <span>…)
        linea = ' '.join(linea.split())
        if re.search(r'\w', linea):
            salida.append(linea)
    return salida


def secuencia_de_texto(texto):
    """Las líneas con texto en orden, con '' por cada salto de párrafo; las líneas que solo tienen markup no cuentan."""
    texto = re.sub(r'<!--.*?-->', '', texto, flags=re.S)
    salida = []
    for linea in texto.split('\n'):
        if not linea.strip():
            if salida and salida[-1] != '':
                salida.append('')
            continue
        t = lineas_de_texto(linea)
        if t:
            salida.append(t[0])
    while salida and salida[-1] == '':
        salida.pop()
    return salida


def por_bloques(enriquecida):
    """La ficha describe el pasaje por bloques, con una tabla o sin texto: se comprueba que cada línea esté."""
    return any(ETIQUETA.match(l.strip()) or l.strip().startswith('|') for l in enriquecida.split('\n'))


def por_lineas(enriquecida, real):
    """Faltas de la comprobación por líneas (ver el docstring); [] si todo está en el pasaje."""
    reales = set(lineas_de_texto(real))
    faltan = [l for l in lineas_de_texto(enriquecida)
              if l not in reales and not (NOTA_FINAL.match(l) and NOTA_FINAL.match(l).group(1) in reales)]
    for linea in enriquecida.split('\n'):
        if re.match(r'^\*\*Enlaces?\b', linea.strip()):
            faltan += [f'enlace «{t}»' for t in re.findall(r'«([^»]+)»', linea) if t not in real]
        elif re.match(r'^- «[^»]+»', linea.strip()):   # lista de enlaces: «texto»: condición y destino (texto libre)
            t = re.match(r'^- «([^»]+)»', linea.strip()).group(1)
            faltan += [f'enlace «{t}»'] if t not in real else []
        elif linea.strip().startswith('|') and not re.match(r'^\|[\s|:-]+\|$', linea.strip()):
            celdas = [c.strip() for c in linea.strip().strip('|').split('|')][1:]
            faltan += [f'celda «{c}»' for c in celdas if c and c not in real]
    cabecera = [l for l in enriquecida.split('\n') if l.strip().startswith('|')][:1]
    if cabecera:   # la fila de cabecera de la tabla no es un dato
        nombres = [c.strip() for c in cabecera[0].strip().strip('|').split('|')][1:]
        faltan = [f for f in faltan if f not in [f'celda «{n}»' for n in nombres]]
    return faltan


def comparar(ficha_texto, pasajes, modo=None):
    """Lista de errores de una ficha frente a los pasajes ({nombre: {'text': ...}}); [] si coincide o no aplica."""
    meta, cuerpo = cf.partir(ficha_texto)
    if meta is None:
        return ['la ficha no tiene cabecera']
    if meta.get('estado') not in ESTADOS_IMPLEMENTADOS:
        return []
    nombre = meta.get('pasaje', '')
    if not nombre:
        return ['falta `pasaje: <nombre en fuente/>` en la cabecera']
    if nombre not in pasajes:
        return [f'el pasaje «{nombre}» no existe en fuente/']
    enriquecida = cf.secciones(cuerpo).get('narracion enriquecida', '')
    # secciones() ya quita comentarios y recorta; se vuelve a leer en bruto para conservar las líneas vacías
    m = re.search(r'^## Narraci[oó]n enriquecida\s*$(.*?)(?=^## |\Z)', cuerpo, re.S | re.M)
    esperado = normalizar(m.group(1)) if m else ''
    if not enriquecida.strip():
        return ['la ficha no tiene «Narración enriquecida»']
    real = normalizar(pasajes[nombre]['text'])
    if real == esperado:
        return []
    bloques = por_bloques(esperado)
    faltan = por_lineas(esperado, real) if bloques else []
    if (bloques and not faltan) or (not bloques and secuencia_de_texto(esperado) == secuencia_de_texto(real)):
        if modo is not None:
            modo.append('por líneas')
        return []
    if bloques:
        return ['al pasaje le falta texto de la ficha (comprobación por líneas):'] + \
               [('      - ' + f)[:150] for f in faltan[:12]] + (['      …'] if len(faltan) > 12 else [])
    diff = list(difflib.unified_diff(esperado.split('\n'), real.split('\n'),
                                     'ficha (Narración enriquecida)', f'fuente ({nombre})', lineterm='', n=0))
    return ['el pasaje no coincide con la ficha:'] + [('      ' + l)[:150] for l in diff[:14]] + \
           (['      …'] if len(diff) > 14 else [])


def carpeta_de(capitulo, raiz=ROOT):
    """Dónde vive el pasaje de una ficha: `Capitulo N/fuente/` o, para `capitulo: verdad`, `shared/verdad/`."""
    if capitulo in ('verdad', 'comun', 'aviso'):
        return os.path.join(raiz, 'shared', capitulo)
    return os.path.join(raiz, f'Capitulo {capitulo}', 'fuente') if capitulo.isdigit() else None


DISPLAY_LITERAL = re.compile(r'\(display:\s*"([^"]+)"\s*\)')


def expandir_comunes(pasajes, comunes, profundidad=4):
    """Sustituye en cada pasaje los `(display: "X")` literales a un pasaje X de `shared/comun/` por el texto de X (sin
    su comentario de cabecera), para que el texto común a varios capítulos se compare con la ficha de cada capítulo
    como si estuviera escrito en el pasaje (T-191). Solo nombres literales; hasta `profundidad` niveles."""
    def expandir(texto, nivel):
        if nivel == 0:
            return texto
        return DISPLAY_LITERAL.sub(
            lambda m: expandir(re.sub(r'^\s*<!--.*?-->', '', comunes[m.group(1)]['text'], count=1, flags=re.S), nivel - 1)
            if m.group(1) in comunes else m.group(0), texto)
    return {n: dict(p, text=expandir(p['text'], profundidad)) for n, p in pasajes.items()}


def pasajes_del_capitulo(n, raiz=ROOT):
    """Pasajes de la carpeta de una ficha; los de un capítulo, con los `(display:)` a `shared/comun/` ya expandidos."""
    carpeta = carpeta_de(str(n), raiz)
    if carpeta is None:
        return None
    if not os.path.isdir(carpeta):
        return None
    pasajes = lt.collect([carpeta])[0]
    comun = os.path.join(raiz, 'shared', 'comun')
    if str(n).isdigit() and os.path.isdir(comun):
        pasajes = expandir_comunes(pasajes, lt.collect([comun])[0])
    return pasajes


def enriquecida_de(ficha_texto):
    """La «Narración enriquecida» de una ficha, normalizada y con sus líneas vacías; '' si no tiene."""
    _, cuerpo = cf.partir(ficha_texto)
    m = re.search(r'^## Narraci[oó]n enriquecida\s*$(.*?)(?=^## |\Z)', cuerpo, re.S | re.M)
    return normalizar(m.group(1)) if m else ''


def mostrar_formas(fichas):
    avisos = 0
    for f in fichas:
        with open(f, encoding='utf-8') as fh:
            enriquecida = enriquecida_de(fh.read())
        if not enriquecida:
            continue
        modo = 'por bloques' if por_bloques(enriquecida) else 'literal (texto y saltos de párrafo en el mismo orden)'
        print(f'== {f}: comparación {modo}')
        for forma, linea in clasificar(enriquecida):
            if forma != 'vacía':
                print(f'   {forma:<15} {linea[:100]}')
        for aviso in formas_dudosas(enriquecida):
            avisos += 1
            print(f'   AVISO {aviso}')
    return 1 if avisos else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('rutas', nargs='+')
    ap.add_argument('--formas', action='store_true', help='cómo se tratará cada línea de la narración enriquecida')
    a = ap.parse_args()
    fichas = cf.recoger(a.rutas, False)
    if a.formas:
        return mostrar_formas(fichas)
    total, comprobadas, cache = 0, 0, {}
    for f in fichas:
        with open(f, encoding='utf-8') as fh:
            texto = fh.read()
        meta, _ = cf.partir(texto)
        if not meta or meta.get('estado') not in ESTADOS_IMPLEMENTADOS:
            continue
        comprobadas += 1
        cap = meta.get('capitulo', '')
        if cap not in cache:
            cache[cap] = pasajes_del_capitulo(cap)
        sitio = f'shared/{cap}/' if cap in ('verdad', 'comun', 'aviso') else 'Capitulo %s/fuente/' % cap
        modo = []
        errores = ['no se encuentra ' + sitio] if cache[cap] is None else comparar(texto, cache[cap], modo)
        if errores:
            total += 1
            print(f'ERROR {f}')
            for e in errores:
                print(f'   - {e}' if not e.startswith('      ') else e)
        else:
            extra = f' (por líneas)' if modo else ''
            print(f'OK    {f}  [{meta["estado"]}] = «{meta["pasaje"]}»{extra}')
    print(f'{comprobadas} ficha(s) implementada(s) comprobada(s), {total} con diferencias.')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
