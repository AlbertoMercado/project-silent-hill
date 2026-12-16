#!/usr/bin/env python3
"""Confirma que el cap. 3 alcanza las 14 combinaciones de su PALABRA y que cada una escribe su palabra (T-041).

`tools/contar_combinaciones.py` usa paseos aleatorios, que casi nunca llegan a «perdido» (leer el expediente
entero y defenderse dos veces de Marta). Este script las juega de verdad, una ruta por combinación, sin pasajes de
prueba ni atajos: con la clave del cap. 2 (SPEED sin cuchillo, GRATEFUL con él), el dibujo de la cafetería, el
expediente completo, el candado y la salida por el patio. Compara la palabra del cap. 3 (la primera pieza del código de salida, P-003)
con tests/combinaciones/capitulo-3.json (la tabla que también lee tools/test_codigo.py).

Uso (desde la raíz; unos 5 minutos):
  python3 tools/confirmar_combinaciones.py
Código de salida: 0 las 14 coinciden · 1 alguna no se alcanza o escribe otra palabra.
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'tools'))
from jugar_capitulo import Partida  # noqa: E402

DIBUJO = ['Ir a la cafetería', 'Acercarse a la mesa', 'Coger la hoja', 'Volver al hall']
SALA = ['Ir a los aseos', 'Volver al hall']   # volver de una sala: Hartmann abre la consulta (D-06)
EXPEDIENTE = ['Entrar en la sala de consultas', 'Revisar el archivador', 'Leer expediente', 'Siguiente →',
              'Siguiente →', 'Cerrar expediente']
LLAVE = ['Ir a la puerta principal', 'Alejarse de la puerta', 'Asomarse a la recepción', 'Examinar el candado',
         ('escribir', '0812'), 'Probar la combinación', 'Salir de la recepción']
PATIO = ['Subir las escaleras', 'Alejarse de la escalera', 'Salir al patio', 'Ir con Cheshire', 'Salir por la valla',
         'Cruzar la valla']
DESDE_207 = ['Mirar a su alrededor', 'Tumbarse en la cama', 'Ignorar a Cheshire', 'Volver al hall']


def ruta(fragmentos, cuchillo, dibujo):
    """(clave, pasos) para llegar al epílogo con esa combinación."""
    clave = 'SPEED' if cuchillo == 'nunca' else 'GRATEFUL'
    pasos = list(DIBUJO if dibujo == 'si' else SALA)
    if fragmentos == 1:
        pasos += EXPEDIENTE   # primer encuentro con Marta, en la consulta
        if cuchillo in ('nunca', 'guardado'):
            pasos += ['Esquivar a Marta', 'Volver al hall']
        else:
            pasos += ['Defenderse con el cuchillo', 'Apartarse de la pared']
        if cuchillo == 'perdido':   # segundo encuentro, en la recepción: Marta la desarma (D-13)
            pasos += LLAVE + ['Defenderse con el cuchillo'] + DESDE_207
    elif cuchillo == 'usado':
        pasos += LLAVE + ['Defenderse con el cuchillo', 'Apartarse de la pared']
    return clave, pasos + PATIO


def main():
    fichero = os.path.join(RAIZ, 'tests', 'combinaciones', 'capitulo-3.json')
    tabla = json.load(open(fichero, encoding='utf-8'))['combinaciones']
    errores = []
    for combinacion, esperada in tabla.items():
        f, c, d = combinacion.split('|')
        clave, pasos = ruta(int(f), c, d)
        try:
            with Partida(3) as p:
                p.empezar(clave)
                for paso in pasos:
                    if isinstance(paso, tuple):
                        p.escribir(paso[1])
                    else:
                        p.pulsar(paso)
                if p.errores() or 'FIN CAPÍTULO 3' not in p.texto():
                    raise RuntimeError(f'no llega al final: {p.errores()}')
                codigo = (p.variable('codigo_final') or '').replace('the string ', '').strip('"')
        except Exception as e:   # noqa: BLE001  (el enlace que falta o el error de Harlowe, en el informe)
            errores.append(f'{combinacion}: {str(e).splitlines()[0][:150]}')
            print(f'✗ {combinacion}: no se alcanza', flush=True)
            continue
        palabra = codigo.split('_')[0]   # PALABRA_REGISTRO_C_A (P-003): la palabra del cap. 3 es la primera pieza
        marca = 'ok' if palabra == esperada else f'✗ el fichero dice {esperada}'
        if palabra != esperada:
            errores.append(f'{combinacion}: {palabra}, el fichero dice {esperada}')
        print(f'{combinacion.replace("|", " | ")} | {codigo} | {marca}', flush=True)
    for e in errores:
        print('ERROR', e)
    print('TODO CORRECTO' if not errores else f'{len(errores)} ERROR(ES)')
    return 1 if errores else 0


if __name__ == '__main__':
    sys.exit(main())
