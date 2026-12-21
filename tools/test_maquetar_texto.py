#!/usr/bin/env python3
"""Prueba de tools/maquetar_texto.py (T-142): casos de la regla y los caps. 1 y 2 reales.

Uso: python3 tools/test_maquetar_texto.py
"""
import glob
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import maquetar_texto as mq  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = '(text-colour:yellow)[Samantha:] —'
C = '(text-colour:purple)[Cheshire: ] —'
fallos = []


def caso(nombre, ok):
    print(('ok    ' if ok else 'FALLA ') + nombre)
    if not ok:
        fallos.append(nombre)


def igual(nombre, texto, esperado):
    obtenido = mq.maquetar(texto)
    caso(nombre, obtenido == esperado and mq.problemas(esperado) == [])
    if obtenido != esperado:
        print('      obtenido:', repr(obtenido))


# La regla
igual('narración seguida: sobra la línea vacía', 'Uno.\n\nDos.', 'Uno.\nDos.')
igual('diálogo tras narración: falta la línea vacía', f'Uno.\n{S}Hola.', f'Uno.\n\n{S}Hola.')
igual('narración tras diálogo: falta la línea vacía', f'{S}Hola.\nUno.', f'{S}Hola.\n\nUno.')
igual('diálogos seguidos: juntos', f'{S}Hola.\n\n{C}Hola.', f'{S}Hola.\n{C}Hola.')
igual('dos líneas vacías se quedan en una', f'Uno.\n\n\n{S}Hola.', f'Uno.\n\n{S}Hola.')
igual('opciones tras una línea vacía', 'Uno.\n[[Ir->Hall]]', 'Uno.\n\n[[Ir->Hall]]')
igual('opciones dentro de un (if:)', 'Uno.\n(if: $a is 1)[(link-goto: "Ir", "Hall")<br>]\\',
      'Uno.\n\n(if: $a is 1)[(link-goto: "Ir", "Hall")<br>]\\')
igual('opciones seguidas: no se tocan', 'Uno.\n\n[[A]]\n[[B]]', 'Uno.\n\n[[A]]\n[[B]]')
igual('diálogo dentro de un hook', f'Uno.\n(if: $a)[{S}Hola.]', f'Uno.\n\n(if: $a)[{S}Hola.]')

# Lo que no se juzga
igual('tras «\\» (línea unida) no se juzga', 'Uno.\\\n\nDos.', 'Uno.\\\n\nDos.')
igual('con código entre medias no se juzga', 'Uno.\n(set:$a to 1)\n\nDos.', 'Uno.\n(set:$a to 1)\n\nDos.')
igual('un título o un documento van con sus líneas vacías',
      '<span class="titulo">T</span>\n\nUno.\n\n<div class="pagina-libro">Doc.</div>\n\nDos.',
      '<span class="titulo">T</span>\n\nUno.\n\n<div class="pagina-libro">Doc.</div>\n\nDos.')
igual('dentro del papel de varias líneas no se juzga',
      '<div class="pagina-libro">\nUno.\n\nDos.\n</div>', '<div class="pagina-libro">\nUno.\n\nDos.\n</div>')
igual('comentario que acaba en texto', '<!-- lee: — -->Uno.\n\nDos.', '<!-- lee: — -->Uno.\nDos.')
caso('clase: código sin texto', mq.clase('(display:"_frag/x")') == 'X' and mq.clase('}') == 'X')
caso('clase: narración en un hook', mq.clase('(if: _mujer)[El recuerdo.]\\') == 'N')
caso('clase: gancho con nombre sin texto (T-191)', mq.clase('|opciones>[(display:"_frag/x")(display:"_frag/y")]\\') == 'X'
     and mq.clase('(if:_x)|opciones>[(display:"_frag/x")]') == 'X')
caso('clase: texto dentro de un gancho con nombre', mq.clase('|nota>[El papel cruje.]') == 'N')
caso('clase: enlace de (link:)', mq.clase('(link: "Volver al hall")[') == 'O')

# Ficheros: pasajes que no se juzgan y fichas
tmp = tempfile.mkdtemp()
try:
    tw = os.path.join(tmp, 'x.twee')
    with open(tw, 'w', encoding='utf-8') as fh:
        fh.write(':: Estilo [stylesheet]\na{}\n\nb{}\n\n:: Escena\nUno.\n\nDos.\n\n:: Aviso de contenido\nUno.\n\nDos.\n')
    caso('twee: solo la escena', [n for n, _ in mq.revisar_fichero(tw)] == [9])
    mq.revisar_fichero(tw, aplicar=True)
    caso('twee: --aplicar toca solo la escena',
         open(tw, encoding='utf-8').read() ==
         ':: Estilo [stylesheet]\na{}\n\nb{}\n\n:: Escena\nUno.\nDos.\n\n:: Aviso de contenido\nUno.\n\nDos.\n')
    md = os.path.join(tmp, 'f.md')
    with open(md, 'w', encoding='utf-8') as fh:
        fh.write('## Tono\nA.\n\nB.\n\n## Narración\nUno.\n\nDos.\n\n**Enlaces**\n- «Ir»: va a `Hall`.\n\n'
                 '## Narración enriquecida\nUno.\n' + S + 'Hola.\n\n**Enlaces**\n- x\n\n## AÑADIDOS\n- a\n\n- b\n')
    mq.revisar_fichero(md, aplicar=True)
    caso('ficha: solo «Narración» y «Narración enriquecida», hasta «**Enlaces**»',
         open(md, encoding='utf-8').read() ==
         '## Tono\nA.\n\nB.\n\n## Narración\nUno.\nDos.\n\n**Enlaces**\n- «Ir»: va a `Hall`.\n\n'
         '## Narración enriquecida\nUno.\n\n' + S + 'Hola.\n\n**Enlaces**\n- x\n\n## AÑADIDOS\n- a\n\n- b\n')
    av = os.path.join(tmp, 'aviso.md')
    with open(av, 'w', encoding='utf-8') as fh:
        fh.write('---\npasaje: Aviso de contenido\n---\n## Narración\nUno.\n\nDos.\n')
    caso('ficha del aviso de contenido: no se juzga', mq.revisar_fichero(av) == [])
finally:
    shutil.rmtree(tmp)

# Los caps. 1 y 2, de donde sale la regla, la cumplen salvo dos líneas conocidas (las arregla T-143)
reales = sum((mq.revisar_fichero(f) for c in (1, 2)
              for f in sorted(glob.glob(os.path.join(ROOT, f'Capitulo {c}', 'fuente', '*.twee')))), [])
caso(f'caps. 1 y 2 reales: como mucho 2 líneas fuera de la regla ({len(reales)})', len(reales) <= 2)

print('\nTODO CORRECTO' if not fallos else f'\n{len(fallos)} FALLO(S)')
sys.exit(1 if fallos else 0)
