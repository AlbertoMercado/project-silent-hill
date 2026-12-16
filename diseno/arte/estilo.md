# Bloques de estilo

Cada bloque se pega **idéntico** en cada prompt. No se reescribe ni se resume: si cambia una palabra, cambia el dibujo. Si un bloque no convence, se cambia aquí, se anota en el registro y desde entonces se usa la versión nueva.

Van en inglés porque Gemini sigue mejor así las instrucciones largas (las descripciones de Jorge en `web/art-bible.json` también lo están).

`tools/prompt_arte.py` lee los bloques de este fichero: cada uno es el bloque de código bajo su título `## <nombre>`.

## anime
Estilo de la parte narrativa: personajes, escenas y pósters. Sale de `Samantha Anime Style.png`, `Cheshire Anime Style v0.2.png`, `Poster - Capitulo 1 - V1.0.png` y `Poster Capitulo 2 - Anime Style.png`.
```
Anime illustration for a psychological horror story. Clean, confident linework; cel shading with soft gradients. Muted, desaturated palette of olive greens, slate blues, greys and dusty browns, with only small touches of saturated colour (purple, blue). Low-key, moody lighting with deep shadows. Realistic body proportions (no chibi, no exaggerated features). Expressive anime faces and eyes. Setting, when shown: a run-down psychiatric hospital with worn tiles, metal beds and dim fluorescent light.
```

## hoja
Hoja de personaje: para fijar a un personaje antes de usarlo en escenas. Sale de las hojas «boceto» y «color» de Cheshire, Samantha, Hartmann y Marta. Se usa **junto con** `anime`.
```
Character design sheet. The same character shown three times, full body, side by side, at the same scale: a neutral front view, a second pose, and a third pose showing the emotion requested. Identical outfit, hairstyle and proportions in all three. Plain warm off-white paper background, soft even lighting, no scenery, no props unless listed, no text labels.
```

## dibujo-justin
Los dibujos que Justin hace dentro de la historia (el de Cheshire felina del cap. 3, D-22). Sale de `Dibujo de Justin - Cheshire felina v1.0.jpg`, aprobado por su estilo, no por sus detalles. **No** se usa junto con `anime`.
```
A teenager's traditional drawing in charcoal and graphite on rough off-white paper. Heavy cross-hatching, smudged dark shading around the figure, loose expressive strokes, slightly unfinished edges. Anime-influenced style, monochrome, with the visible texture of the paper.
```

## siempre
Restricciones que van al final de **todos** los prompts.
```
Do not add any text, letters, captions, labels, signatures or watermarks. Do not add any character, animal or object that is not described. Keep every described detail of the characters exactly as written: clothes, colours, hair and accessories. Correct anatomy: five fingers per hand, no extra limbs.
```

## poster
Pósters de capítulo. Se usa **junto con** `anime`. El título se pone después con `tools/titulo_poster.py`, con la misma tipografía en todos los capítulos: Gemini cambia las letras y se come las tildes, como en los primeros bocetos de los caps. 1 y 2.
```
Vertical 2:3 movie-poster composition. Leave the bottom fifth of the image as dark, empty space for a title that will be added later.
```
