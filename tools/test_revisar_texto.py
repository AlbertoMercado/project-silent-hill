#!/usr/bin/env python3
"""Pruebas de tools/revisar_texto.py: cada comprobación con un caso que debe saltar y otro que no.

Uso: python3 tools/test_revisar_texto.py     (código de salida 0 = todo bien)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revisar_texto as rt  # noqa: E402

CANON = {'Samantha', 'Cheshire', 'Hartmann', 'Marta', 'Sam', 'Samuel', 'Blackwood'}
fallos = 0


def mensajes(texto, nivel=None):
    return [m for n, _, m in rt.revisar(texto, CANON) if nivel in (None, n)]


def salta(nombre, texto, fragmento, nivel):
    global fallos
    ms = mensajes(texto, nivel)
    bien = any(fragmento in m for m in ms)
    print(('ok    ' if bien else 'FALLA ') + f'salta: {nombre}' + ('' if bien else f'  -> {ms}'))
    fallos += 0 if bien else 1


def no_salta(nombre, texto, fragmento):
    global fallos
    ms = mensajes(texto)
    bien = not any(fragmento in m for m in ms)
    print(('ok    ' if bien else 'FALLA ') + f'no salta: {nombre}' + ('' if bien else f'  -> {ms}'))
    fallos += 0 if bien else 1


# --- BLOQUEA: markup roto -------------------------------------------------------
salta('corchete sin cerrar', 'Texto con [un hook abierto', 'corchetes', rt.BLOQUEA)
salta('paréntesis sin cerrar', 'Texto (set: $a to 1', 'paréntesis', rt.BLOQUEA)
salta('comentario sin cerrar', 'Texto <!-- sin cerrar', 'comentario', rt.BLOQUEA)
no_salta('markup bien cerrado', 'Texto [[Ir|Sitio]] y (if: $a)[hola] <!-- ok -->', 'sin pareja')
no_salta('paréntesis dentro de un comentario', 'Texto <!-- ( -->', 'paréntesis')

# --- AVISO: puntuación y formato ---------------------------------------------------
salta('doble espacio', 'Hola  mundo.', 'doble espacio', rt.AVISO)
no_salta('espacio simple', 'Hola mundo.', 'doble espacio')
no_salta('doble espacio tras la etiqueta del hablante (HTML lo colapsa)', '(text-colour:purple)[Cheshire: ]  —Hola.', 'doble espacio')
no_salta('celda de tabla con paréntesis que parece macro (T-185)', '| (sube: sí) | Subir por la pendiente | Mirador |', 'doble espacio')
salta('doble espacio junto a una macro', 'Hola  (print: $a) mundo.', 'doble espacio', rt.AVISO)
salta('falta espacio tras los dos puntos', 'Dijo:hola.', 'falta espacio tras «:»', rt.AVISO)
no_salta('condición en cursiva de la ficha (T-185)', '*Con Cheshire:* A su lado, Cheshire avanza.', 'falta espacio')
salta('espacio antes de la coma', 'Hola , mundo.', 'espacio antes', rt.AVISO)
no_salta('puntos suspensivos con espacio', 'Pues... bien.', 'espacio antes')
salta('falta espacio tras la coma', 'Hola,mundo.', 'falta espacio tras', rt.AVISO)
no_salta('decimales', 'Son 3,5 metros.', 'falta espacio')
salta('¿ sin cerrar', '¿Qué quieres.', '¿ ?', rt.AVISO)
salta('? sin abrir', 'Qué quieres?', '¿ ?', rt.AVISO)
no_salta('interrogación completa', '¿Qué quieres?', '¿ ?')
salta('¡ sin cerrar', '¡Cuidado.', '¡ !', rt.AVISO)
salta('comillas sin cerrar', 'Dice “hola.', 'comillas sin pareja', rt.AVISO)
salta('comillas rectas', 'Dice "hola".', 'comillas rectas', rt.AVISO)
no_salta('comillas rectas dentro de una macro', '(set: $a to "x")', 'comillas rectas')
no_salta('macro multilínea con cadenas', '(set: $a to (cond:\n  $b, "SI",\n  "NO"))', 'comillas rectas')
salta('palabra repetida', 'Entra en en la sala.', 'repetida', rt.AVISO)
salta('diálogo con guion', '- Hola, dice ella.', 'raya larga', rt.AVISO)
no_salta('enlace de la plantilla de fichas (T-185)', '- «Recoger el papel»: solo en el caso 2; lleva a `Valla Dibujo`.', 'raya larga')
salta('cursiva sin cerrar', 'Es //muy raro.', 'cursiva', rt.AVISO)

# --- AVISO: diálogo -------------------------------------------------------------------
salta('color del hablante equivocado', '(text-colour:red)[Samantha:] —Hola.', 'color red', rt.AVISO)
no_salta('color correcto', '(text-colour:yellow)[Samantha:] —Hola.', 'color')
no_salta('ocre de Samantha en la Verdad', '(text-colour:#7a5c00)[Samantha:] —Hola.', 'color')
salta('color en hex equivocado', '(text-colour:#ff0000)[Chico:] —Hola.', 'color #ff0000', rt.AVISO)
no_salta('chica pelirroja no es Cheshire', '(text-colour:#ff69b4)[Chica pelirroja:] —Hola.', 'color')
salta('falta la raya tras la etiqueta', '(text-colour:yellow)[Samantha:] Hola.', 'raya larga', rt.AVISO)
no_salta('acotación entre etiqueta y raya', '(text-colour:yellow)[Samantha] (nerviosa): —Hola.', 'raya larga')
salta('etiqueta sin dos puntos', '(text-colour:yellow)[Samantha] —Hola.', 'sin dos puntos', rt.AVISO)
no_salta('[Mujer] va sin dos puntos (bible/estilo.md, T-185)', '(text-colour:#cece3b)[Mujer] —¡Tú! ¡Fuera!', 'sin dos puntos')

# --- AVISO: estilo ----------------------------------------------------------------------
salta('nombre mal escrito', 'Samanta abre la puerta.', 'se parece', rt.AVISO)
salta('otro nombre mal escrito', 'Hartman cierra la carpeta.', 'se parece', rt.AVISO)
no_salta('nombre bien escrito', 'Samantha abre la puerta con Cheshire.', 'se parece')
salta('nombre en minúscula', 'Entonces cheshire sonríe.', 'minúscula', rt.AVISO)
no_salta('variable con nombre dentro de una macro', '(if: $ignora_cheshire)[Sigue.]', 'minúscula')
salta('adverbios encadenados', 'Avanza lentamente, respira profundamente y mira fijamente.', '-mente', rt.AVISO)
no_salta('dos adverbios no bastan', 'Avanza lentamente y respira profundamente.', '-mente')
salta('tres comparaciones', 'Es como un hielo, como una piedra y como el metal.', 'comparaciones', rt.AVISO)
salta('palabra comodín repetida', 'Algo extraño. Un olor extraño.', 'comodín', rt.AVISO)
no_salta('una vez no es comodín', 'Algo extraño.', 'comodín')

# --- Ficha: enriquecida frente a base --------------------------------------------------------
BASE = '(text-colour:yellow)[Samantha:] —Hola.\n[[Salir|Pasillo]] ' + 'Entra en la sala y mira. ' * 10
h = rt.comparar_con_base(BASE, BASE)
print(('ok    ' if h == [] else 'FALLA ') + 'texto idéntico: sin hallazgos', h if h else '')
fallos += 0 if h == [] else 1
h = rt.comparar_con_base(BASE, BASE.replace('[[Salir|Pasillo]]', ''))
bien = any(n == rt.BLOQUEA and 'pierde' in m for n, _, m in h)
print(('ok    ' if bien else 'FALLA ') + 'bloquea: la enriquecida pierde un enlace', '' if bien else h)
fallos += 0 if bien else 1
h = rt.comparar_con_base(BASE, BASE + ' (goto: "Otro")')
bien = any(n == rt.BLOQUEA and 'añade' in m for n, _, m in h)
print(('ok    ' if bien else 'FALLA ') + 'bloquea: la enriquecida añade una macro', '' if bien else h)
fallos += 0 if bien else 1
h = rt.comparar_con_base(BASE, BASE + ' ' + 'Más texto sensorial nuevo. ' * 12)
bien = any(n == rt.AVISO and 'longitud' in m for n, _, m in h)
print(('ok    ' if bien else 'FALLA ') + 'aviso: longitud fuera de ±20 %', '' if bien else h)
fallos += 0 if bien else 1
h = rt.comparar_con_base(BASE, BASE.replace('—Hola.', '—Adiós.'))
bien = any('diálogo' in m for _, _, m in h)
print(('ok    ' if bien else 'FALLA ') + 'aviso: diálogo cambiado', '' if bien else h)
fallos += 0 if bien else 1

# --- Semáforo y ortografía inyectada -----------------------------------------------------------
bien = rt.semaforo([]) == rt.OK and rt.semaforo([(rt.AVISO, 1, 'x')]) == rt.AVISO and \
    rt.semaforo([(rt.AVISO, 1, 'x'), (rt.BLOQUEA, 0, 'y')]) == rt.BLOQUEA
print(('ok    ' if bien else 'FALLA ') + 'semáforo OK / AVISO / BLOQUEA')
fallos += 0 if bien else 1
import re  # noqa: E402
fake = lambda frase: [w for w in re.findall(r'[a-záéíóúñ]+', frase.lower()) if w == 'presigues']  # noqa: E731
ms = [m for _, _, m in rt.revisar('¿Por qué me presigues?', CANON, fake)]
bien = any('presigues' in m for m in ms)
print(('ok    ' if bien else 'FALLA ') + 'ortografía: se conecta un corrector y avisa de «presigues»', '' if bien else ms)
fallos += 0 if bien else 1




# --- Ortografía con Hunspell y tiempo verbal (T-056), con diccionario y analizador simulados -----------
class FalsoHunspell:
    """Sustituye al Dictionary de spylls: conoce solo estas palabras."""
    palabras = {'por', 'qué', 'me', 'comprender', 'preguntando', 'dejemos', 'dar', 'dé', 'está', 'código'}

    def lookup(self, w):
        return w in self.palabras


def ok(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre, '' if condicion else detalle)
    fallos += 0 if condicion else 1


corr, motivo = rt.corrector_ortografia(FalsoHunspell(), propias={'mantra'})
ok('ortografía: avisa de «presigues»', motivo is None and corr('¿Por qué me presigues?') == ['presigues'], motivo)
ok('ortografía: la lista del proyecto y los nombres de canon no avisan', corr('Mantra de Samantha y Cheshire.') == [])
ok('ortografía: no mira variables, código entre `` ni mayúsculas',
   corr('El $codigo_final, `habitacion_207` y GAME OVER') == [])
for palabra, valida in (('comprenderla', True), ('preguntándose', True), ('preguntandose', False),
                        ('dejémoslo', True), ('dejemoslo', False), ('dármelo', True), ('darmelo', False),
                        ('déme', True), ('estáte', True)):
    ok(f'ortografía: pronombres pegados, «{palabra}» {"válida" if valida else "avisa"}', (corr(palabra) == []) == valida,
       corr(palabra))
ok('ortografía: sin spylls o sin diccionario se omite con un motivo',
   rt.OMITIDA_SIN_SPYLLS.startswith('ORTOGRAFÍA OMITIDA') and rt.OMITIDA_SIN_DICCIONARIO.startswith('ORTOGRAFÍA OMITIDA'))


class Tok:
    def __init__(self, pos, modo, tiempo):
        self.pos_, self._m = pos, {'Mood': [modo], 'Tense': [tiempo]}
        self.morph = self

    def get(self, k):
        return self._m.get(k, [])


def falso_nlp(texto):
    """Cada palabra que termina en «ó» o «aba» es un pasado; en «a», un presente (basta para probar la cuenta)."""
    out = []
    for w in re.findall(r'\w+', texto):
        if w.endswith(('ó', 'aba')):
            out.append(Tok('VERB', 'Ind', 'Past'))
        elif w.endswith('a'):
            out.append(Tok('VERB', 'Ind', 'Pres'))
    return out


cuenta, motivo = rt.analizador_tiempo(falso_nlp)
pasado = 'Entró. Miró. Caminaba. Giró.'
ok('tiempo verbal: avisa de una escena en pasado', bool(rt.aviso_tiempo(cuenta, pasado)))
ok('tiempo verbal: no avisa con menos de 3 pasados', not rt.aviso_tiempo(cuenta, 'Entró. Mira. Camina. Gira.'))
ok('tiempo verbal: no cuenta el diálogo (raya, hablante, «»)',
   re.findall(r'\w+', rt.narracion('—Entró y miró.\n(text-colour:yellow)[Samantha:] —Giró.\nDijo «entró, miró».\nCamina.'))
   == ['Dijo', 'Camina'])
ok('tiempo verbal: documentos y recuerdos quedan fuera',
   rt.es_documento({'nombre': '_frag/verdad/1/pagina/1'}) and rt.es_documento({'etiquetas': ['recuerdo']})
   and rt.es_documento({'capitulo': 'verdad'}) and not rt.es_documento({'nombre': 'Hall', 'etiquetas': ['escena']}))

# --- Capítulos reales: nunca debe bloquear -------------------------------------------------------------
bloqueos = []
for n in (1, 2):
    for nombre, texto, base in rt.unidades(os.path.join(rt.ROOT, f'Capitulo {n}', 'fuente')):
        bloqueos += [(nombre, m) for nv, _, m in rt.revisar(texto, CANON) if nv == rt.BLOQUEA]
bien = not bloqueos
print(('ok    ' if bien else 'FALLA ') + 'capítulos 1 y 2 reales: ningún pasaje bloquea', '' if bien else bloqueos[:3])
fallos += 0 if bien else 1

print(f'\n{"TODO CORRECTO" if not fallos else str(fallos) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
