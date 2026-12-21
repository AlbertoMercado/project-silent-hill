#!/usr/bin/env python3
"""Pruebas de tools/comprobar_pasaje.py. Uso: python3 tools/test_comprobar_pasaje.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comprobar_pasaje as cp  # noqa: E402

fallos = 0
TEXTO = ('Samantha empuja la puerta.\n\n(text-colour:yellow)[Samantha:] —¿Hay alguien?\n\n'
         'El eco no responde.\n\n[[Salir|Pasillo]]')


def ficha(estado='implementada', narracion_enriquecida=TEXTO, pasaje='Puerta'):
    cab = f'---\nid: cap9/puerta\ncapitulo: 9\nestado: {estado}\n' + (f'pasaje: {pasaje}\n' if pasaje else '') + '---\n'
    return cab + f'## Narración\nbase\n\n## Narración enriquecida\n{narracion_enriquecida}\n\n## AÑADIDOS\nNinguno\n'


def pasajes(texto):
    return {'Puerta': {'text': texto, 'tags': []}}


def caso(nombre, errores, debe_pasar, fragmento=''):
    global fallos
    bien = (not errores) if debe_pasar else (bool(errores) and any(fragmento in e for e in errores))
    print(('ok    ' if bien else 'FALLA ') + nombre + ('' if bien else f'  -> {errores}'))
    fallos += 0 if bien else 1


CABECERA = '<!-- lee: $estado | escribe: nada -->\n'
caso('texto idéntico', cp.comparar(ficha(), pasajes(TEXTO)), True)
caso('la cabecera «lee/escribe» y la marca final no cuentan',
     cp.comparar(ficha(), pasajes(CABECERA + TEXTO + '\n\n<!-- -->')), True)
caso('espacios al final de línea no cuentan', cp.comparar(ficha(), pasajes(TEXTO.replace('puerta.', 'puerta.   '))), True)
caso('una palabra cambiada', cp.comparar(ficha(), pasajes(TEXTO.replace('empuja', 'abre'))), False, 'no coincide')
caso('se pierde un enlace', cp.comparar(ficha(), pasajes(TEXTO.replace('[[Salir|Pasillo]]', ''))), False, 'no coincide')
caso('párrafos pegados (falta una línea vacía)', cp.comparar(ficha(), pasajes(TEXTO.replace('puerta.\n\n', 'puerta.\n'))), False, 'no coincide')
# Por líneas (T-005): solo markup añadido en una ficha literal; fichas por bloques y con tabla
caso('ficha literal: una línea solo de markup añadida vale (por líneas)',
     cp.comparar(ficha(), pasajes(TEXTO.replace('El eco', '(set:$x to 1)\nEl eco'))), True)
caso('ficha literal: el markup de un hook cambia y el texto no (por líneas)',
     cp.comparar(ficha(narracion_enriquecida='(if: $a)[Hola.]\n(link: "Ir")[(go-to: "X")]'),
                 pasajes('(if: $a)[Hola.]\\\n(link: "Ir")[\n(set:_y to 2)\n(go-to: "X")\n]')), True)
ACOTACION = 'Habla.\n\n//[clic; siseo de la cinta]//\n\nCalla.'
caso('acotación entre corchetes escapada con verbatim (T-176, por líneas)',
     cp.comparar(ficha(narracion_enriquecida=ACOTACION), pasajes(ACOTACION.replace('//[', '//`[').replace(']//', ']`//'))), True)
caso('acotación escapada con verbatim pero con el texto cambiado',
     cp.comparar(ficha(narracion_enriquecida=ACOTACION), pasajes('Habla.\n\n//`[clic]`//\n\nCalla.')), False, 'no coincide')
BLOQUES = ('**Entrada**\n\nSamantha entra.\n\n**Bloque A. Con llave**\n\n*Si ya la tiene:*\nLa llave pesa.\n\n'
           '**Enlace:** «Volver al hall».')
caso('por bloques: todo el texto y el enlace están', cp.comparar(ficha(narracion_enriquecida=BLOQUES),
     pasajes('Samantha entra.\n(if: $llave)[La llave pesa.]\n(link: "Volver al hall")[(go-to: "Hall")]')), True)
caso('por bloques: falta una línea', cp.comparar(ficha(narracion_enriquecida=BLOQUES),
     pasajes('Samantha entra.\n(link: "Volver al hall")[(go-to: "Hall")]')), False, 'La llave pesa')
caso('por bloques: falta el enlace', cp.comparar(ficha(narracion_enriquecida=BLOQUES),
     pasajes('Samantha entra.\nLa llave pesa.')), False, 'enlace «Volver al hall»')
LISTA = 'Entra.\n\n**Enlaces**\n- «Hacer cola»: solo si aún no la ha hecho.\n- «Volver al hall»: siempre.'
caso('lista de enlaces: están', cp.comparar(ficha(narracion_enriquecida=LISTA),
     pasajes('Entra.\n(link-goto: "Hacer cola", "Cola")\n(link: "Volver al hall")[(go-to: "Hall")]')), True)
caso('lista de enlaces: falta uno', cp.comparar(ficha(narracion_enriquecida=LISTA),
     pasajes('Entra.\n(link: "Volver al hall")[(go-to: "Hall")]')), False, 'enlace «Hacer cola»')
PUENTE = ('Entra.\n\n**Enlaces**\n- «Preguntar»: muestra el puente y el fragmento.\n'
          '  Puente (los dos casos): «—¡Espera! —Se vuelve.»\n- «Volver al hall»: siempre.')
caso('lista de enlaces: texto citado en una línea sangrada, está', cp.comparar(ficha(narracion_enriquecida=PUENTE),
     pasajes('Entra.\n(link: "Preguntar")[—¡Espera! —Se vuelve.]\n(link: "Volver al hall")[(go-to: "Hall")]')), True)
caso('lista de enlaces: texto citado en una línea sangrada, falta', cp.comparar(ficha(narracion_enriquecida=PUENTE),
     pasajes('Entra.\n(link: "Preguntar")[]\n(link: "Volver al hall")[(go-to: "Hall")]')), False, '—¡Espera! —Se vuelve.')
COND = 'Entra.\n\n**Común**\n\n*Con la mujer:* —No…\n*Sin ella:* —¿Qué?\n\n**Orden**\n1. Primero, el susto.\n\nFIN (con el formato de título)'
caso('condición en la línea, lista numerada y nota final: están', cp.comparar(ficha(narracion_enriquecida=COND),
     pasajes('Entra.\n(if: _m)[—No…]\\\n(else:)[—¿Qué?]\n<span class="titulo">FIN</span>')), True)
caso('condición en la línea: falta el texto', cp.comparar(ficha(narracion_enriquecida=COND),
     pasajes('Entra.\n(if: _m)[—No…]\n<span class="titulo">FIN</span>')), False, '—¿Qué?')
caso('nota final: falta lo de antes del paréntesis', cp.comparar(ficha(narracion_enriquecida=COND),
     pasajes('Entra.\n(if: _m)[—No…]\\\n(else:)[—¿Qué?]')), False, 'FIN (con el formato de título)')
CITA = 'Lee:\n\n> *Primera línea.*\n> *Segunda.*\n\n**Enlaces**\n- «Volver al hall»: siempre.'
caso('cita «> » de la ficha en <blockquote>', cp.comparar(ficha(narracion_enriquecida=CITA),
     pasajes('Lee:\n\n<blockquote>*Primera línea.*\n*Segunda.*</blockquote>\n\n(link-goto: "Volver al hall", "Hall")')), True)
TABLA = '| destino | pasaje | texto |\n|---|---|---|\n| sala | Sala | Ir a la sala |'
caso('tabla: las celdas están', cp.comparar(ficha(narracion_enriquecida=TABLA),
     pasajes('(set:$t to (a:(dm:"pasaje", "Sala", "texto", "Ir a la sala")))')), True)
caso('tabla: falta una celda', cp.comparar(ficha(narracion_enriquecida=TABLA),
     pasajes('(set:$t to (a:(dm:"pasaje", "Sala", "texto", "Ir")))')), False, 'celda «Ir a la sala»')
caso('el pasaje no existe', cp.comparar(ficha(pasaje='Otra'), pasajes(TEXTO)), False, 'no existe')
caso('falta el campo pasaje', cp.comparar(ficha(pasaje=''), pasajes(TEXTO)), False, 'falta `pasaje')
caso('verificada también se comprueba', cp.comparar(ficha('verificada'), pasajes('otro texto')), False, 'no coincide')
caso('ficha aún no implementada: se salta', cp.comparar(ficha('aprobada'), pasajes('otro texto')), True)
caso('sin narración enriquecida', cp.comparar(ficha(narracion_enriquecida=''), pasajes(TEXTO)), False, 'Narración enriquecida')
caso('sin cabecera', cp.comparar('## Narración\nx', pasajes(TEXTO)), False, 'cabecera')
caso('capitulo: verdad -> shared/verdad/ (T-043)', [] if cp.carpeta_de('verdad', '/r') == os.path.join('/r', 'shared', 'verdad') else [cp.carpeta_de('verdad', '/r')], True)
caso('capitulo: 3 -> Capitulo 3/fuente/', [] if cp.carpeta_de('3', '/r') == os.path.join('/r', 'Capitulo 3', 'fuente') else [cp.carpeta_de('3', '/r')], True)
caso('capitulo: comun -> shared/comun/ (T-022)', [] if cp.carpeta_de('comun', '/r') == os.path.join('/r', 'shared', 'comun') else [cp.carpeta_de('comun', '/r')], True)
caso('capitulo: aviso -> shared/aviso/ (T-039)', [] if cp.carpeta_de('aviso', '/r') == os.path.join('/r', 'shared', 'aviso') else [cp.carpeta_de('aviso', '/r')], True)
# Formas de la narración enriquecida (T-130)
BLOQUES = '**Bloque A**\nEntra.\n\n**Enlaces**\n- «Volver al hall»: siempre.\n  Puente: «—¡Espera!»'
formas = [f for f, _ in cp.clasificar(BLOQUES) if f != 'vacía']
caso('formas: etiqueta, texto, enlace, cita',
     [] if formas == ['etiqueta', 'texto', 'enlace', 'enlace', 'cita'] else [str(formas)], True)
caso('formas: ficha literal, todo es texto',
     [] if {f for f, _ in cp.clasificar('Entra.\n\n—Hola.')} == {'texto', 'vacía'} else ['no'], True)
caso('formas: sin avisos en una ficha correcta', cp.formas_dudosas(BLOQUES), True)
for nombre, linea in (('viñeta', '- Si tiene el cuchillo, lo saca.'), ('título', '### Variante'),
                      ('flecha', 'Al hall → Hall'), ('condición sin cursiva', 'Si visitó la escalera:'),
                      ('corchetes', '[nota: falta el texto]'), ('sangrada', '  Luego se va.')):
    caso(f'formas: avisa de {nombre}', cp.formas_dudosas('**Bloque A**\nEntra.\n' + linea), False)
caso('formas: un diálogo que termina en dos puntos no es condición',
     cp.formas_dudosas('**Bloque A**\nCuando vuelve a mirar, la chica ya no está. Dice algo, y lee en voz alta:'), True)
# T-191: un (display:) literal a un pasaje de shared/comun/ cuenta como su texto
COMUN = {'_frag/comun/eco': {'text': '<!-- lee: — | escribe: — -->El eco no responde.', 'tags': []}}
CON_DISPLAY = TEXTO.replace('El eco no responde.', '(display: "_frag/comun/eco")')
caso('display a shared/comun: se expande y coincide',
     cp.comparar(ficha(), cp.expandir_comunes(pasajes(CON_DISPLAY), COMUN)), True)
caso('display a shared/comun sin expandir: no coincide', cp.comparar(ficha(), pasajes(CON_DISPLAY)), False, 'no coincide')
caso('display a un pasaje que no es común: se deja tal cual',
     cp.comparar(ficha(), cp.expandir_comunes(pasajes(TEXTO.replace('El eco no responde.', '(display: "Otro")')), COMUN)),
     False, 'no coincide')
caso('capitulo desconocido -> sin carpeta', [] if cp.carpeta_de('x', '/r') is None else [cp.carpeta_de('x', '/r')], True)

print(f'\n{"TODO CORRECTO" if not fallos else str(fallos) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
