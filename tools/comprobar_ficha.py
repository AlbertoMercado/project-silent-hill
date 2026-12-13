#!/usr/bin/env python3
"""Comprueba fichas de pasaje: campos obligatorios y puertas de estado.

Uso:
  python3 tools/comprobar_ficha.py diseno/cap3/fichas/hall.md [más fichas o carpetas]
  python3 tools/comprobar_ficha.py diseno/cap3/fichas --contra-git HEAD

Estados: esqueleto -> preparada -> enriquecida -> aprobada -> implementada -> verificada.
Puertas (una ficha no puede declarar un estado si no cumple lo anterior):
  esqueleto     Objetivo narrativo y Hechos obligatorios con contenido
  preparada     + sección "Narración" con texto
  enriquecida   + "Narración enriquecida" con texto, y secciones AÑADIDOS y DUDAS
  aprobada      + campo `aprobacion: AAAA-MM-DD` (lo rellena el autor)
  implementada  igual que aprobada, más `pasaje: <nombre en fuente/>` (nunca sin narración enriquecida aprobada)
  verificada    igual que aprobada
Además, los ids de personajes/lugares deben existir en bible/.
Con --contra-git REF: una ficha solo puede avanzar un paso respecto a REF.
Desde `enriquecida`, avisa (sin error) de las líneas de la «Narración enriquecida» que parecen descripción pero el
comparador exigiría como texto del pasaje (T-130; formas admitidas en `diseno/_plantilla.md`, detalle línea a línea con
`python3 tools/comprobar_pasaje.py --formas <ficha>`).
Al recorrer carpetas se ignoran `diseno.md`, `esquema-autor.md` y la guía de arte `diseno/arte/` (no son fichas) y los ficheros
que empiezan por "_" (plantilla y notas), estos salvo con --incluir-plantillas. Código de salida 0 = todo bien; 1 = errores.
"""
import argparse
import glob
import os
import re
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# No son fichas: el diseño del capítulo (lo comprueba comprobar_grafo.py) y el esquema literal del autor.
NO_FICHAS = {'diseno.md', 'esquema-autor.md'}
ESTADOS = ['esqueleto', 'preparada', 'enriquecida', 'aprobada', 'implementada', 'verificada']
CLAVES = ['id', 'capitulo', 'estado', 'tipo', 'personajes', 'lugares',
          'lee_estado', 'escribe_estado', 'salidas', 'longitud']
SECCIONES_VACIAS_OK = {'ninguno', 'ninguna', 'ninguno.', 'ninguna.', 'n/a'}


def sin_acentos(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def clave_seccion(titulo):
    """'## Hechos obligatorios (lista; ...)' -> 'hechos obligatorios'."""
    t = re.sub(r'\(.*', '', titulo)
    return sin_acentos(t).strip().lower()


def partir(texto):
    m = re.match(r'---\n(.*?)\n---\n?(.*)', texto, re.S)
    if not m:
        return None, texto
    meta = {}
    for linea in m.group(1).splitlines():
        linea = re.sub(r'\s+#.*$', '', linea).rstrip()
        if ':' in linea:
            k, v = linea.split(':', 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def secciones(cuerpo):
    cuerpo = re.sub(r'<!--.*?-->', '', cuerpo, flags=re.S)
    out, actual = {}, None
    for linea in cuerpo.splitlines():
        if linea.startswith('## '):
            actual = clave_seccion(linea[3:])
            out[actual] = []
        elif actual is not None:
            out[actual].append(linea)
    return {k: '\n'.join(v).strip() for k, v in out.items()}


def con_contenido(s):
    """True si la sección tiene algo más que guiones o líneas vacías."""
    return bool(s) and bool(re.sub(r'[\s\-*•]+', '', s))


def ids_canon(carpeta):
    ids = set()
    for f in glob.glob(os.path.join(ROOT, 'bible', carpeta, '*.md')):
        with open(f, encoding='utf-8') as fh:
            m = re.search(r'^id:\s*(\S+)', fh.read(), re.M)
        if m:
            ids.add(m.group(1))
    return ids


def lista(v):
    return [x.strip() for x in v.strip().strip('[]').split(',') if x.strip()]


def comprobar(texto, personajes_ok=None, lugares_ok=None):
    """Devuelve la lista de errores de una ficha."""
    meta, cuerpo = partir(texto)
    if meta is None:
        return ['no tiene cabecera ---...---']
    errores = [f'falta el campo `{k}`' for k in CLAVES if not meta.get(k)]
    estado = meta.get('estado', '')
    if estado and estado not in ESTADOS:
        return errores + [f'estado `{estado}` no válido (usa: {", ".join(ESTADOS)})']
    if not estado:
        return errores
    n = ESTADOS.index(estado)
    sec = secciones(cuerpo)

    def exige(nombre, desde):
        if n >= ESTADOS.index(desde) and not con_contenido(sec.get(nombre, '')):
            errores.append(f'estado `{estado}` exige la sección «{nombre}» con contenido')

    exige('objetivo narrativo', 'esqueleto')
    exige('hechos obligatorios', 'esqueleto')
    exige('narracion', 'preparada')
    exige('narracion enriquecida', 'enriquecida')
    if n >= ESTADOS.index('enriquecida'):
        for nombre in ('anadidos', 'dudas'):
            alt = {'anadidos': 'añadidos'}.get(nombre, nombre)
            clave = next((k for k in sec if sin_acentos(k) == sin_acentos(alt)), None)
            if clave is None or not (con_contenido(sec[clave]) or sec[clave].lower() in SECCIONES_VACIAS_OK):
                errores.append(f'estado `{estado}` exige la sección {alt.upper()} (o «Ninguno»)')
    if n >= ESTADOS.index('aprobada'):
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', meta.get('aprobacion', '')):
            errores.append(f'estado `{estado}` exige `aprobacion: AAAA-MM-DD` (la rellena el autor)')
    if n >= ESTADOS.index('implementada') and not meta.get('pasaje'):
        errores.append(f'estado `{estado}` exige `pasaje: <nombre del pasaje en fuente/>`')
    if personajes_ok is not None:
        for p in lista(meta.get('personajes', '')):
            if p not in personajes_ok:
                errores.append(f'personaje `{p}` no existe en bible/personajes/')
    if lugares_ok is not None:
        for l in lista(meta.get('lugares', '')):
            if l not in lugares_ok:
                errores.append(f'lugar `{l}` no existe en bible/lugares/')
    return errores


def avisos_de_forma(texto):
    """Avisos de formato de la «Narración enriquecida» desde `enriquecida` (T-130). No son errores."""
    import comprobar_pasaje as cp   # aquí y no arriba: comprobar_pasaje importa este módulo
    estado = estado_de(texto)
    if estado not in ESTADOS or ESTADOS.index(estado) < ESTADOS.index('enriquecida'):
        return []
    return cp.formas_dudosas(cp.enriquecida_de(texto))


def estado_de(texto):
    meta, _ = partir(texto)
    return (meta or {}).get('estado')


def estado_en_git(ruta, ref):
    r = subprocess.run(['git', 'show', f'{ref}:{os.path.relpath(ruta, ROOT)}'], cwd=ROOT,
                       capture_output=True, text=True)
    return estado_de(r.stdout) if r.returncode == 0 else None


def recoger(rutas, incluir_plantillas):
    out = []
    for r in rutas:
        if os.path.isdir(r):
            for f in sorted(glob.glob(os.path.join(r, '**', '*.md'), recursive=True)):
                base = os.path.basename(f)
                if base in NO_FICHAS or os.sep + 'arte' + os.sep in os.path.relpath(f, ROOT).join([os.sep, os.sep]):
                    continue
                if incluir_plantillas or not base.startswith('_'):
                    out.append(f)
        else:
            out.append(r)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('rutas', nargs='+')
    ap.add_argument('--contra-git', metavar='REF', help='comprueba que ninguna ficha avanza más de un paso respecto a REF')
    ap.add_argument('--incluir-plantillas', action='store_true')
    a = ap.parse_args()
    pj, lg = ids_canon('personajes'), ids_canon('lugares')
    fichas = recoger(a.rutas, a.incluir_plantillas)
    if not fichas:
        print('No hay fichas que comprobar.')
        return 0
    total = 0
    for f in fichas:
        with open(f, encoding='utf-8') as fh:
            texto = fh.read()
        errores = comprobar(texto, pj, lg)
        if a.contra_git:
            antes, ahora = estado_en_git(os.path.abspath(f), a.contra_git), estado_de(texto)
            if antes in ESTADOS and ahora in ESTADOS and ESTADOS.index(ahora) > ESTADOS.index(antes) + 1:
                errores.append(f'salta de `{antes}` a `{ahora}`: solo se avanza un paso por sesión')
        if errores:
            total += len(errores)
            print(f'ERROR {f}')
            for e in errores:
                print(f'   - {e}')
        else:
            print(f'OK    {f}  [{estado_de(texto)}]')
        for aviso in avisos_de_forma(texto):
            print(f'   AVISO {aviso}')
    return 1 if total else 0


if __name__ == '__main__':
    sys.exit(main())
