# Guía de arte (estilo narrativo)

Cómo se hacen con Gemini las imágenes de la parte narrativa (personajes, escenas, pósters) sin perder coherencia. El lector 3D de Jorge tiene su propio estilo, más realista, y su propia guía en `web/art-bible.json`. Esta no la toca; las dos comparten el canon de `bible/`.

## Por qué se pierde la coherencia
1. **Lo que el prompt no dice, lo decide Gemini**, y cada vez de una forma distinta. Por eso cada personaje tiene una ficha con todo lo que no cambia.
2. **Describir a un personaje con otras palabras da otra persona.** La descripción y el estilo se pegan siempre idénticos.
3. **El texto solo no basta.** Lo que mantiene a un personaje igual es adjuntar sus imágenes de referencia aprobadas.
4. **Cambiar varias cosas a la vez lo descoloca todo.** Se cambia una cosa por intento, editando la imagen buena en lugar de generar otra desde cero.

## Qué hay aquí
| fichero | qué es |
|---|---|
| `estilo.md` | los bloques de estilo fijos: `anime` (narrativa), `hoja` (hoja de personaje), `dibujo-justin`, `poster` y `siempre` (restricciones) |
| `personajes/<id>.md` | una ficha visual por personaje: la descripción para el prompt, de dónde sale cada rasgo (id de canon o «solo arte»), las referencias que se adjuntan, lo que no puede salir nunca y las divergencias del arte actual |
| `registro.md` | cada imagen aprobada: fichero, prompt exacto, referencias adjuntas y fecha. Para poder repetirla o variarla |

## Cómo se hace una imagen
1. **Personaje nuevo:** primero su ficha (si está en `preguntas`, el autor contesta y se escribe la descripción). Luego su **hoja de personaje**:
   ```bash
   python3 tools/prompt_arte.py --estilo hoja --personajes valerie --escena "second pose: working on a book, frustrated; third pose: turning with contempt"
   ```
   La hoja aprobada se guarda en `Concept Art/Personajes/<Nombre>/`, se añade a «Referencias» de su ficha, y la ficha pasa a `aprobada`.
2. **Escena o póster:** con las fichas aprobadas.
   ```bash
   python3 tools/prompt_arte.py --estilo poster --personajes samantha,cheshire --escena "..."
   ```
   El script imprime el prompt completo y la lista de imágenes que hay que **adjuntar en Gemini** antes de enviarlo.
   Si una referencia contradice la ficha (por ejemplo, la camiseta de Samantha sale crema en sus imágenes), dilo en la escena: «The reference image shows a cream t-shirt; draw it pure white.» Gemini hace más caso a la imagen que al texto.
3. **Corregir:** sobre la imagen que más se acerque, se pide un solo cambio cada vez: «Change only X. Keep everything else exactly the same.»
   Editando, Gemini cambia detalles (un color, una prenda, un objeto, la postura de una mano), pero no la edad, la complexión ni las proporciones de un personaje: devuelve casi la misma imagen. Si un primer intento no cambia nada, no se insiste: se genera de cero con el mismo prompt y ese rasgo en la primera frase de la escena (por ejemplo, «Important: Cheshire is a young teenager of about sixteen, clearly smaller and younger-looking than Samantha»).
   **Miradas cruzadas:** en las escenas de dos personajes que se miran, Gemini suele dejar a uno mirando a otro sitio (la biblioteca y la cafetería del tráiler del cap. 3: Samantha miraba al vacío o al billete). Se revisa siempre ampliando las caras (`imagen_arte.py recortar`) y se corrige con una edición, que funciona a la primera: «Change only Samantha's eyes and head: she turns her head slightly to the left and looks directly at <personaje>, meeting <su mirada>, with the same <expresión>. Keep everything else exactly the same.»
   **Gestos:** «through gritted teeth» o un ceño muy marcado dan un gesto agresivo, aunque se pida cansancio u obsesión (Derek en el patio). Para cansancio, boca abierta y jadeo desde el prompt. **Encuadre:** el contrapicado («low angle… looms large») no siempre sale; si importa, va en la primera frase de la escena.
   **Paisajes:** aunque se pida «no other shore», Gemini añade montañas en el horizonte (póster del cap. 4). Una edición que las cambia por niebla funciona a la primera. **Un lugar ya dibujado** (la mansión): con la imagen aprobada adjunta, una edición «replace… with the mansion from the attached poster» lo copia fielmente (campo abierto del cap. 4).
   **Siluetas:** aunque se pida «pure black silhouette», Gemini dibuja piel y anatomía en sombra (la sombra del cap. 4). Se revisa aclarando la imagen y se corrige con una edición: «completely flat, pure black silhouette with no visible skin… or any anatomical detail».
4. **Aprobar:** se guarda en `Concept Art/` con su versión (`v1.0`), con el nombre sin tildes mientras esté abierta T-150, con `python3 tools/imagen_arte.py guardar <imagen> "Concept Art/…/<nombre> v1.0.png"` (pasa a PNG y nunca sobrescribe) y se apunta en `registro.md` con el prompt exacto y las ediciones. Para revisarla antes, `imagen_arte.py cuadricula` y `recortar` amplían una zona.

## Reglas
- **El texto manda.** Si una imagen buena contradice el canon, se queda como referencia de estilo, pero la ficha visual sigue el canon (es el caso del dibujo de Justin).
- **«Solo arte»:** los rasgos que no están en el texto (los guantes rojos y las llaves de Marta, la carpeta y las llaves de Hartmann; todos se quedan) los decide el autor. Si alguno debe aparecer en el texto, pasa a `bible/` por el camino normal (diseno-narrativo).
- **Spoilers:** una imagen pública (póster, portada) no puede enseñar nada marcado `SPOILER-NO-REVELAR`. Por ejemplo, que Cheshire y Samantha son la misma persona, o las cicatrices bajo los guantes.
- **El título del póster** se pone después, con `tools/titulo_poster.py` (misma tipografía en todos los capítulos; el primero, el del cap. 3).

## Quién lo mantiene
El rol **arte** (`prompts/roles/arte.md`; proceso paso a paso en la skill `.claude/skills/arte/`): esta guía, los bloques de estilo, las fichas visuales (salen del canon, con la aprobación del autor), el registro y las imágenes de `Concept Art/`. Los scripts que usa (`tools/prompt_arte.py`, `tools/imagen_arte.py` y `tools/titulo_poster.py`) los mantiene **arquitectura**; un hecho que falte en el canon, **diseno-narrativo** (T-148).
