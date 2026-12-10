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
salta('cursiva sin cerrar', 'Es //muy raro.', 'cursiva', rt.AVISO)

# --- AVISO: diálogo -------------------------------------------------------------------
salta('color del hablante equivocado', '(text-colour:red)[Samantha:] —Hola.', 'color red', rt.AVISO)
no_salta('color correcto', '(text-colour:yellow)[Samantha:] —Hola.', 'color')
salta('falta la raya tras la etiqueta', '(text-colour:yellow)[Samantha:] Hola.', 'raya larga', rt.AVISO)
no_salta('acotación entre etiqueta y raya', '(text-colour:yellow)[Samantha] (nerviosa): —Hola.', 'raya larga')
salta('etiqueta sin dos puntos', '(text-colour:yellow)[Samantha] —Hola.', 'sin dos puntos', rt.AVISO)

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



class FalsoCorrector:
    """Sustituye a SpellChecker: conoce solo las palabras de `palabras` (T-114)."""
    palabras = set()

    def __init__(self, language):
        self.word_frequency = self

    def unknown(self, ws):
        return {w for w in ws if w not in self.palabras}

    def load_words(self, ws):
        self.palabras = self.palabras | set(ws)


class SoloLemas(FalsoCorrector):
    palabras = {'padre', 'decir', 'haber', 'por', 'que', 'me'}


class Completo(FalsoCorrector):
    palabras = {'había', 'padres', 'dijo', 'por', 'qué', 'me'}


corr, motivo = rt.corrector_ortografia(SoloLemas)
bien = corr is None and motivo == rt.OMITIDA_LEMAS
print(('ok    ' if bien else 'FALLA ') + 'ortografía: un diccionario solo de lemas (pyspellchecker ≥ 0.8) se omite con aviso',
      '' if bien else motivo)
fallos += 0 if bien else 1
corr, motivo = rt.corrector_ortografia(Completo)
bien = corr is not None and motivo is None and corr('¿Por qué me presigues?') == ['presigues']
print(('ok    ' if bien else 'FALLA ') + 'ortografía: un diccionario con flexiones se usa y avisa de «presigues»',
      '' if bien else motivo)
fallos += 0 if bien else 1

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
