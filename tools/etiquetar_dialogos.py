#!/usr/bin/env python3
"""Pone la etiqueta de hablante con su color (bible/estilo.md) a las líneas de diálogo que no la llevan.

Se escribió para el cap. 3, cuyos diálogos no decían quién hablaba. Funciona en dos pasos, para que quien
decide el hablante de cada línea sea una persona y no el script:

1. `--listar` saca una plantilla con cada línea de diálogo sin etiqueta: `fichero:línea<TAB>?<TAB>texto`.
2. Se cambia cada «?» por la clave del hablante (tabla ETIQUETAS; `python3 tools/etiquetar_dialogos.py --claves`)
   y se aplica. El texto de la tercera columna se comprueba contra el fichero: si la línea se movió, no toca nada.

Una línea de diálogo empieza por la raya «—», al principio de la línea, tras el cierre «}» de un bloque `{ }`, tras
el corchete de un `(if:)[`, `(else:)[` o `(else-if:)[` (también tras «}»), o tras el fin de un comentario `-->`. La
etiqueta se mete justo antes de la raya.

Con `--fichas <carpeta>` la misma etiqueta se pone en las fichas (`*.md`) cuyas líneas tienen el mismo diálogo,
también tras una condición en cursiva (`*Con la mujer:* —…`), para que `comprobar_pasaje.py` siga casando. Si un
mismo diálogo tiene dos hablantes distintos en la asignación, no se toca en las fichas y se avisa.

Uso:
  python3 tools/etiquetar_dialogos.py --claves
  python3 tools/etiquetar_dialogos.py --listar "Capitulo 4/fuente" shared/verdad > asignacion.txt
  python3 tools/etiquetar_dialogos.py asignacion.txt --fichas diseno/cap4/fichas [--prueba]
`--prueba` dice qué cambiaría sin escribir. Después: build, test_recorridos (regrabar con --actualizar) y
comprobar_pasaje. Código de salida 0 = bien; 1 = asignación con errores (no se escribe nada).
"""
import argparse
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Clave -> etiqueta. Fuente: bible/estilo.md («Diálogo»). Si cambia allí, cambia aquí.
ETIQUETAS = {
    'S': '(text-colour:yellow)[Samantha:]',
    'SV': '(text-colour:#7a5c00)[Samantha:]',  # Samantha sobre el papel de los fragmentos de la Verdad
    'C': '(text-colour:purple)[Cheshire: ]',
    'CH': '(text-colour:purple)[Chica:]',  # Cheshire antes de presentarse
    'H': '(text-colour:navy)[Dr. Hartmann:]',
    'M': '(text-colour:red)[Enfermera Marta:]',
    'MU': '(text-colour:#cece3b)[Mujer]',
    'V': '(text-colour:#ff69b4)[Chica pelirroja:]',
    'D': '(text-colour:green)[Deportista:]',
    'J': '(text-colour:#c0803a)[Chico:]',
    'CJ': '(text-colour:grey)[Cajera:]',
    'R': '(text-colour:grey)[Recepcionista:]',
}
# Raya al principio, tras «}» (cierre de un bloque `{ }`, T-155), tras un `(if:)[` (también tras «}») o tras «-->».
PASAJE_RE = re.compile(r'^(?:.*-->|\}*(?:\((?:if|else-if|else|unless)[^\[]*\)\[)?)(?=—)')
FICHA_RE = re.compile(r'^(\*[^*]+:\* )?(?=—)')


def dialogo(resto):
    """El diálogo sin el cierre de gancho ni la continuación del final («…]\\» → «…»)."""
    return resto.rstrip().rstrip('\\').rstrip(']').rstrip()


def ficheros(rutas):
    for r in rutas:
        if os.path.isdir(r):
            yield from sorted(glob.glob(os.path.join(r, '**', '*.twee'), recursive=True))
        else:
            yield r


def listar(rutas, salida=sys.stdout):
    n = 0
    for f in ficheros(rutas):
        with open(f, encoding='utf-8') as fh:
            for i, linea in enumerate(fh.read().split('\n'), 1):
                if 'text-colour' in linea or not PASAJE_RE.match(linea):
                    continue
                salida.write(f'{os.path.relpath(f, ROOT) if os.path.isabs(f) else f}:{i}\t?\t{linea[:100]}\n')
                n += 1
    return n


def leer_asignacion(texto, base=ROOT):
    """Devuelve ({fichero: {línea: clave}}, errores). Comprueba claves y que la línea siga siendo la misma."""
    mapa, errores = {}, []
    for k, fila in enumerate(texto.splitlines(), 1):
        if not fila.strip() or fila.startswith('#'):
            continue
        partes = fila.split('\t', 2)
        m = re.match(r'^(.*):(\d+)$', partes[0])
        if len(partes) < 3 or not m:
            errores.append(f'fila {k}: formato «fichero:línea<TAB>clave<TAB>texto»')
            continue
        f, n, clave, texto_fila = m.group(1), int(m.group(2)), partes[1].strip(), partes[2]
        if clave not in ETIQUETAS:
            errores.append(f'fila {k}: clave «{clave}» desconocida (--claves)')
            continue
        ruta = f if os.path.isabs(f) else os.path.join(base, f)
        try:
            with open(ruta, encoding='utf-8') as fh:
                lineas = fh.read().split('\n')
        except OSError:
            errores.append(f'fila {k}: no existe {f}')
            continue
        if n > len(lineas) or not lineas[n - 1].startswith(texto_fila):
            errores.append(f'fila {k}: {f}:{n} ya no es «{texto_fila[:50]}»')
            continue
        if 'text-colour' in lineas[n - 1] or not PASAJE_RE.match(lineas[n - 1]):
            errores.append(f'fila {k}: {f}:{n} ya tiene etiqueta o no empieza por raya')
            continue
        mapa.setdefault(ruta, {})[n] = clave
    return mapa, errores


def aplicar(mapa, carpetas_fichas=(), prueba=False):
    """Etiqueta pasajes y fichas. Devuelve (líneas de pasaje, líneas de ficha, avisos)."""
    dialogos, avisos, n_pasaje = {}, [], 0
    for ruta, asignadas in mapa.items():
        with open(ruta, encoding='utf-8') as fh:
            lineas = fh.read().split('\n')
        for n, clave in asignadas.items():
            s = lineas[n - 1]
            i = PASAJE_RE.match(s).end()
            d = dialogo(s[i:])
            dialogos.setdefault(d, set()).add(clave)
            lineas[n - 1] = s[:i] + ETIQUETAS[clave] + ' ' + s[i:]
            n_pasaje += 1
        if not prueba:
            with open(ruta, 'w', encoding='utf-8') as fh:
                fh.write('\n'.join(lineas))
    for d, claves in dialogos.items():
        if len(claves) > 1:
            avisos.append(f'«{d[:60]}» tiene varios hablantes ({", ".join(sorted(claves))}): fichas sin tocar')
    n_ficha = 0
    for carpeta in carpetas_fichas:
        for p in sorted(glob.glob(os.path.join(carpeta, '**', '*.md'), recursive=True)):
            with open(p, encoding='utf-8') as fh:
                lineas = fh.read().split('\n')
            cambiado = False
            for j, s in enumerate(lineas):
                m = FICHA_RE.match(s)
                if 'text-colour' in s or not m:
                    continue
                claves = dialogos.get(s[m.end():].rstrip())
                if claves and len(claves) == 1:
                    lineas[j] = s[:m.end()] + ETIQUETAS[next(iter(claves))] + ' ' + s[m.end():]
                    cambiado, n_ficha = True, n_ficha + 1
            if cambiado and not prueba:
                with open(p, 'w', encoding='utf-8') as fh:
                    fh.write('\n'.join(lineas))
    return n_pasaje, n_ficha, avisos


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('rutas', nargs='*', help='la asignación (o, con --listar, ficheros y carpetas .twee)')
    ap.add_argument('--listar', action='store_true', help='saca la plantilla de asignación')
    ap.add_argument('--claves', action='store_true', help='muestra las claves de hablante')
    ap.add_argument('--fichas', action='append', default=[], help='carpeta de fichas que también se etiquetan')
    ap.add_argument('--prueba', action='store_true', help='no escribe; solo cuenta')
    a = ap.parse_args()
    if a.claves:
        for k, v in ETIQUETAS.items():
            print(f'{k:3} {v}')
        return 0
    if a.listar:
        n = listar(a.rutas)
        print(f'{n} línea(s) de diálogo sin etiqueta', file=sys.stderr)
        return 0
    if len(a.rutas) != 1:
        ap.error('hace falta un fichero de asignación (o --listar / --claves)')
    with open(a.rutas[0], encoding='utf-8') as fh:
        mapa, errores = leer_asignacion(fh.read())
    if errores:
        print('\n'.join(errores) + '\nNo se ha cambiado nada.', file=sys.stderr)
        return 1
    n_p, n_f, avisos = aplicar(mapa, [os.path.join(ROOT, c) if not os.path.isabs(c) else c for c in a.fichas],
                               a.prueba)
    for av in avisos:
        print('AVISO', av)
    print(f'{"(prueba) " if a.prueba else ""}pasajes: {n_p} línea(s) · fichas: {n_f} línea(s)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
