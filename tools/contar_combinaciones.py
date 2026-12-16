#!/usr/bin/env python3
"""Cuenta las combinaciones de decisiones que alcanza un capítulo al terminar (T-023, T-041).

Juega el capítulo con paseos aleatorios (los de tools/test_recorridos.py), lee en la pantalla final las
variables que forman el eslabón del capítulo (bible/decisiones.md) y las agrupa. Compara con
tests/combinaciones/capitulo-N.json, que guarda las combinaciones ya confirmadas y la palabra que escribe
el capítulo para cada una (tools/test_codigo.py comprueba con ese fichero la tabla de shared/logic).

Es una cota inferior: los paseos son aleatorios. Lo que confirma un recuento es el análisis del grafo;
este programa avisa si aparece una combinación nueva o una palabra que no le corresponde.

Uso:
  python3 tools/contar_combinaciones.py 2                    # 300 paseos, compara con el fichero
  python3 tools/contar_combinaciones.py 2 --paseos 3000      # más paseos (unos 1,3 s por paseo y proceso)
  python3 tools/contar_combinaciones.py 2 --guardar          # añade al fichero las combinaciones nuevas
Código de salida: 0 todo bien · 1 combinación nueva, palabra distinta o paseo sin final.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'tools'))
import test_recorridos as tr  # noqa: E402

_B = lambda v, k: v.get(k, '') == "the boolean value 'true'"
_S = lambda v, k: v.get(k, '').replace('the string ', '').strip('"')


def _cheshire_cap2(v):
    if not _B(v, 'cheshire_planta_1'):
        return 'sin_encuentro'
    for var, valor in (('ignora_cheshire', 'ignorada'), ('enfado_cheshire', 'enfadada'),
                       ('correr_puerta_principal', 'plan')):
        if _B(v, var):
            return valor
    return 'sin_eleccion'      # no debería darse: si aparece, es una combinación nueva


def _numero(v, k):
    return v.get(k, '').replace('the number ', '')


def _dibujo_cap3(v):
    """«Dibujo» en el inventario al terminar (el panel enseña cada elemento como estado.inventario.1st, 2nd…)."""
    return 'si' if any(k.startswith('estado.inventario.') and _S(v, k) == 'Dibujo' for k in v) else 'no'


# Por capítulo: (texto que marca la pantalla final, variable con el código, dimensiones -> función de las variables).
# La palabra del capítulo sale de su código de salida con palabra_del_codigo() (docs/CODIGO-ENCADENADO.md, §1).
CAPITULOS = {
    2: ('FIN CAPÍTULO 2', 'codigo_final', {
        'encuentro': lambda v: 'si' if _B(v, 'ataque_planta_3') else 'no',
        'herida': lambda v: 'si' if _B(v, 'herida') else 'no',
        'cuchillo': lambda v: _S(v, 'estado.cuchillo'),
        'cheshire': _cheshire_cap2,
    }),
    3: ('FIN CAPÍTULO 3', 'codigo_final', {   # eslabón del cap. 3 (_datos/codigo/cap3; D-25); T-041
        'fragmentos': lambda v: _numero(v, 'estado.verdad'),
        'cuchillo': lambda v: _S(v, 'estado.cap3.cuchillo'),
        'dibujo': _dibujo_cap3,
    }),
}


def fichero(n):
    return os.path.join(RAIZ, 'tests', 'combinaciones', f'capitulo-{n}.json')


def compilar(n):
    """Compila el capítulo en un temporal (no toca Capitulo N/build/, que publica implementacion)."""
    d = f'Capitulo {n}'
    inc = ['shared/style', 'shared/logic'] if os.path.exists(os.path.join(RAIZ, d, 'fuente', '_historia.twee')) else []
    if inc and os.path.isdir(os.path.join(RAIZ, 'shared', 'aviso')):   # como tools/build.sh
        inc.append('shared/aviso')
    if inc and n >= 3:
        inc += [d for d in ('shared/juego', 'shared/comun', 'shared/verdad') if os.path.isdir(os.path.join(RAIZ, d))]
    sal = tempfile.NamedTemporaryFile(suffix='.html', delete=False).name
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    subprocess.run(['tweego', '-o', sal, *inc, os.path.join(d, 'fuente')], cwd=RAIZ, env=env, check=True)
    return sal


def palabra_del_codigo(codigo, n):
    """Palabra del capítulo n en su código de salida. Con el registro (P-003, T-158) es la primera pieza
    (PALABRA_REGISTRO_C_A); con la cadena antigua (hasta T-159 en el cap. 3) era la pieza n-1."""
    piezas = codigo.split('_')
    if n >= 3 and piezas[0] in tr._palabras(f'cap{n}'):
        return piezas[0]
    return piezas[n - 2] if len(piezas) > n - 2 else ''


def contar(html, n, paseos, procesos, desde):
    marca, var_palabra, dims = CAPITULOS[n]
    resultado, sin_final = {}, 0
    paseos_ = tr.explorar(html, procesos, semillas=list(range(desde, desde + paseos)), solo_paseos=True,
                          entradas_=tr.entradas(n))   # la clave y el candado del cap. 3 (T-126)
    for paseo in paseos_:
        fin = [s for s in paseo if marca in s['texto']]
        if not fin:
            sin_final += 1
            continue
        v = fin[-1]['vars']
        clave = '|'.join(f(v) for f in dims.values())
        r = resultado.setdefault(clave, {'palabras': set(), 'paseos': 0})
        r['palabras'].add(palabra_del_codigo(_S(v, var_palabra), n))
        r['paseos'] += 1
    return resultado, sin_final


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('capitulo', type=int, choices=sorted(CAPITULOS))
    ap.add_argument('--paseos', type=int, default=300)
    ap.add_argument('--procesos', type=int, default=4)
    ap.add_argument('--desde', type=int, default=1, help='primera semilla (por defecto 1)')
    ap.add_argument('--html', help='HTML ya compilado (por defecto se compila fuente/ en un temporal)')
    ap.add_argument('--guardar', action='store_true', help='añade las combinaciones nuevas al fichero')
    a = ap.parse_args()
    n = a.capitulo
    dims = list(CAPITULOS[n][2])
    html = a.html or compilar(n)
    try:
        encontrado, sin_final = contar(html, n, a.paseos, a.procesos, a.desde)
    finally:
        if not a.html:
            os.unlink(html)
    ruta = fichero(n)
    previo = json.load(open(ruta, encoding='utf-8')) if os.path.exists(ruta) else {'dimensiones': dims, 'combinaciones': {}}
    conocidas = previo['combinaciones']
    errores = []
    print(' | '.join(dims) + ' | palabra | paseos')
    for clave in sorted(encontrado):
        r = encontrado[clave]
        palabras = sorted(r['palabras'])
        marca = ''
        if len(palabras) != 1:
            errores.append(f'{clave}: varias palabras {palabras}')
            marca = '  ✗ varias palabras'
        elif clave not in conocidas:
            errores.append(f'{clave}: combinación nueva ({palabras[0]})')
            marca = '  ✗ NUEVA'
        elif conocidas[clave] != palabras[0]:
            errores.append(f'{clave}: palabra {palabras[0]}, el fichero dice {conocidas[clave]}')
            marca = '  ✗ palabra distinta'
        print(clave.replace('|', ' | ') + f' | {", ".join(palabras)} | {r["paseos"]}{marca}')
    no_vistas = sorted(set(conocidas) - set(encontrado))
    print(f'\n{a.paseos} paseos: {len(encontrado)} combinaciones; en el fichero {len(conocidas)}; '
          f'no vistas en estos paseos: {len(no_vistas)}; paseos sin final: {sin_final}')
    for c in no_vistas:
        print(f'  · no vista (aviso, los paseos son aleatorios): {c} ({conocidas[c]})')
    if sin_final:
        errores.append(f'{sin_final} paseos sin llegar al final (sube MAX_PASOS en test_recorridos.py)')
    if a.guardar:
        for clave, r in encontrado.items():
            if len(r['palabras']) == 1:
                conocidas.setdefault(clave, sorted(r['palabras'])[0])
        previo['combinaciones'] = dict(sorted(conocidas.items()))
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        json.dump(previo, open(ruta, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        open(ruta, 'a', encoding='utf-8').write('\n')
        print(f'Guardado: {os.path.relpath(ruta, RAIZ)}')
    for e in errores:
        print('✗ ' + e)
    return 1 if errores and not a.guardar else 0


if __name__ == '__main__':
    sys.exit(main())
