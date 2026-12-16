# Registro de imágenes

Una fila por imagen aprobada. El prompt se guarda **exacto**, tal como se pegó en Gemini; si es largo, en un bloque bajo la tabla con el nombre de la imagen como título.

Las imágenes anteriores a esta guía no tienen el prompt guardado: valen como referencia, pero no se pueden repetir igual.

| imagen | uso | estilo | prompt | referencias adjuntas | fecha |
|---|---|---|---|---|---|
| `Concept Art/Personajes/Samantha/Samantha Anime Style.png` | referencia de Samantha | anime | no guardado | — | antes de 2026-12 |
| `Concept Art/Personajes/Cheshire/Cheshire Anime Style v0.2.png` | referencia de Cheshire | anime | no guardado | — | antes de 2026-12 |
| `Concept Art/Personajes/Enfermera Marta/Enfermera Marta - Anime Style.png` | referencia de Marta | anime | no guardado | — | antes de 2026-12 |
| `Concept Art/Personajes/Doctor Samuel Hartmann/Doctor Samuel Hartmann - Anime Style.png` | referencia de Hartmann | anime | no guardado | — | antes de 2026-12 |
| `Concept Art/Personajes/Justin/Justin.png` | referencia de Justin | anime | no guardado | — | antes de 2026-12 |
| `Concept Art/Personajes/Justin/Dibujo de Justin - Cheshire felina v1.0.jpg` | estilo `dibujo-justin` (los detalles no siguen la ficha) | dibujo-justin | no guardado | — | 2026-12-13 |
| `Concept Art/Personajes/Valerie/Valerie Anime Style v1.0.png` | referencia de Valerie (presentación) | anime | ver abajo | `Cheshire Anime Style v0.2.png`, solo como estilo, con la frase «Use the attached image only as a style reference. Do not copy the character.» al final del prompt | 2026-12-13 |
| `Concept Art/Personajes/Derek/Derek Anime Style v1.0.png` | referencia de Derek (presentación) | anime | ver abajo | `Valerie Anime Style v1.0.png` como estilo (la recomendada; no consta que se adjuntara) | 2026-12-13 |
| `Concept Art/Escenas/Cheshire & Samantha - Acertijo v1.0.png` | escena del cap. 3: Cheshire tira el acertijo y señala al techo (`_frag/cap3/cheshire/acertijo`) | anime | ver abajo | `Samantha Anime Style.png`, `Cheshire Anime Style v0.2.png`, `Cheshire - color v1.0.png` | 2026-12-16 |
| `Concept Art/Posters/Capitulo 3/Poster Capitulo 3 v1.0.png` | póster del cap. 3, sin título | poster | ver abajo | `Samantha Anime Style.png`, `Cheshire Anime Style v0.2.png`, `Cheshire - color v1.0.png`, `Valerie Anime Style v1.0.png` | 2026-12-16 |
| `Concept Art/Posters/Capitulo 3/Poster Capitulo 3 - La Huida v1.0.png` | póster del cap. 3 con el título «La Huida» | poster + `tools/titulo_poster.py` | ver abajo | — | 2026-12-16 |

### Valerie Anime Style v1.0
Generado con `python3 tools/prompt_arte.py --estilo anime --personajes valerie --escena "Character presentation: Valerie alone, full body, standing in a relaxed but proud pose, one hand holding a closed book against her side, looking at the viewer with cool disdain." --encuadre "Vertical 2:3, full figure from head to shoes, centred, plain dark background with a soft vignette and no scenery."`, con la ficha y `estilo.md` de ese día. Original de Gemini en WebP, 832×1248, guardado en PNG.

### Derek Anime Style v1.0
Generado con `python3 tools/prompt_arte.py --estilo anime --personajes derek --escena "Character presentation: Derek alone, full body, standing with his weight on one leg, fists loosely clenched, shoulders tense, as if he has just stopped running and wants to start again; a light sheen of sweat, intense and impatient look at the viewer." --encuadre "Vertical 2:3, full figure from head to shoes, centred, plain dark background with a soft vignette and no scenery."`, más la frase «Use the attached image only as a style reference. Do not copy the character.» al final. Original de Gemini en WebP, 832×1248, guardado en PNG.

### Cheshire & Samantha - Acertijo v1.0
Generado con `python3 tools/prompt_arte.py --estilo anime --personajes samantha,cheshire --escena "Important: Cheshire is a young teenager of about sixteen, clearly smaller and younger-looking than Samantha. In the dim hall of the hospital, at the foot of the central staircase, Cheshire has just read a small piece of paper and let it drop with disdain. Now she is furious: her head is thrown back, glaring up at the ceiling, one arm raised with her index finger pointing angrily up at nothing, her other hand clenched into a fist; her usual grin is gone, replaced by an angry snarl. A step in front of her, Samantha is bent down low, almost crouching, her arms stretched out to catch the small folded piece of paper just a hand's width above the floor tiles; she looks up at Cheshire with a confused, puzzled expression, eyebrows raised. The reference image shows a cream t-shirt for Samantha; draw it pure white. Cheshire wears tall black leather boots, not combat boots, and black lipstick; her eyes are blue and do not glow." --encuadre "Horizontal 3:2, medium-wide shot at a slightly low angle so Cheshire's raised finger and the ceiling are both in frame and Samantha is in the foreground at the bottom; both characters fully visible from head to shoes."`, con las fichas y `estilo.md` de ese día. Original de Gemini en WebP, 1248×832, guardado en PNG. Aprobada por el autor tal cual (2026-12-16).

La imagen junta dos momentos del texto: Samantha recoge el papel y, después, Cheshire señala al techo. Divergencias que se aceptan:
- Cheshire lleva botines de combate con cordones, no botas altas de cuero (CHE-02), y no se le ven las puntas descoloridas (CHE-01).
- La camiseta de Samantha sale algo crema, no blanca pura (SAM-02).
- El papel ya está en el suelo; en el texto, Samantha lo atrapa a un palmo de las baldosas.
- La escalera también baja a una planta inferior que el canon no tiene, y no se ven la estatua ni la recepción del hall (HOS-01).

### Poster Capitulo 3 v1.0
Hecho por capas: una base con tres personajes y cuatro ediciones sobre ella, un cambio cada vez (`README.md`, paso 3). Original de Gemini en WebP, 832×1248, guardado en PNG. Aprobado por el autor (2026-12-16).

**Base.** Generada con `python3 tools/prompt_arte.py --estilo poster --personajes samantha,cheshire,valerie --escena "Important: the courtyard is very large and open, much wider and deeper than a small yard: a long expanse of cracked concrete, with the far wall distant and small, and plenty of empty ground between the characters. Three characters only, each in her own fixed place in the frame; do not mix their features or clothes. Cheshire is a young teenager of about sixteen, clearly smaller and younger-looking than Samantha. Setting: the hospital's concrete courtyard, enclosed by high, stained walls, under a flat, leaden grey overcast sky; cold, diffuse daylight, no sun. A few iron benches scattered far apart, cracked concrete, patches of dry weeds. RIGHT SIDE: the grey facade of the hospital rises in a strong diagonal, with rows of barred windows on three floors; all windows are dark and empty. At ground level in the facade, a plain open doorway leads back inside; it is dark and empty. BOTTOM CENTRE, foreground: Samantha seen from behind, small in the frame, only her head, shoulders and upper back visible at the bottom edge; her head is clearly tilted back, looking up at the third-floor windows of the facade; we do not see her face. LEFT, mid-ground, well away from Samantha: Valerie sits alone on a black wrought-iron bench, an open book held in both hands, frowning at it in frustration; she does not look at Samantha. RIGHT, mid-ground, at the foot of the high wall, well away from Samantha: a thick mass of dark bushes; Cheshire peeks out between the branches, only her head, shoulders and one gloved hand visible, grinning at Samantha with her slightly too wide grin; her eyes are blue and do not glow, and the tips of her black hair are clearly bleached blonde. The reference image shows a cream t-shirt for Samantha; draw it pure white. No other people in the courtyard; the far wall and the background stay empty." --encuadre "Vertical 2:3. Wide shot from a slightly raised viewpoint behind Samantha, so the whole courtyard opens in front of her, deep and spacious, and the facade's diagonal leads the eye up to the third floor."`, con las fichas y `estilo.md` de ese día. Un primer intento con el mismo prompt, sin la primera frase y con Samantha de cintura para arriba, dio un patio demasiado pequeño: el tamaño del patio no se arregla editando, se regeneró de cero.

**Ediciones,** en este orden, cada una sobre la anterior:
- A, la franja del título (la base dio un rectángulo negro de bordes duros): «Change only the bottom of the image: replace the hard-edged black rectangle with a soft, gradual fade into darkness, so the concrete ground and Samantha's back blend smoothly into deep shadow at the bottom fifth. No hard line. Keep everything else exactly the same.»
- B, la mirada de Samantha: «Change only Samantha's head: tilt it clearly back and to the right, so she is looking up at the third-floor windows of the facade. Keep everything else exactly the same.» **No surtió efecto**; el autor se queda con la mirada al frente (hacia Cheshire y la puerta: las dos salidas).
- C, Derek (descripción de su ficha): «Add only Derek, small in the background, running along the far courtyard wall from left to right, mid-stride, fists clenched, sweaty and out of breath: a young male athlete in his twenties, short messy black hair, strong muscular build, green athletic tracksuit with a few white decorative stripes. Keep everything else exactly the same.»
- D, la mujer de la planta 3 (`Salida Patio`, MUJ-01): «Add only, in one top-floor window on the right side of the facade, a faint pale figure pressed against the glass behind the bars: a curtain of dull, messy blonde hair over her face, and between the strands a tiny glint of two staring blue eyes. Barely visible, small and shadowy, like something you are not sure you saw. Keep everything else exactly the same.»
- E, Justin (descripción de su ficha): «Add only Justin, half hidden in the dark open doorway of the facade, peeking out at Samantha, most of his body in shadow: a thin teenage boy of about seventeen, black hoodie with the hood up, messy dark brown hair falling over his eyes, a gentle, sad expression. Keep everything else exactly the same.»

**Licencias del póster** (aceptadas por el autor: el póster presenta lo que se va a encontrar): Valerie está en la biblioteca, no en el patio (VAL-01); Justin, en la cafetería (JUS-01). Sin figurantes (M-14).

**Divergencias aceptadas:**
- Samantha mira al frente, no a la planta 3 (edición B).
- Justin sonríe un poco; su ficha pide un gesto triste.
- No se ven las puntas descoloridas del pelo de Cheshire (CHE-01), como en todo su arte actual.
- La mujer de la ventana es una silueta pequeña con dos puntos azules: así debe seguir en cualquier variación (MUJ-05, spoiler).

### Poster Capitulo 3 - La Huida v1.0
El póster anterior con el título puesto por `python3 tools/titulo_poster.py "Concept Art/Posters/Capitulo 3/Poster Capitulo 3 v1.0.png" "Concept Art/Posters/Capitulo 3/Poster Capitulo 3 - La Huida v1.0.png" --capitulo 3 --titulo "La Huida"`. Es el primer título puesto fuera de Gemini: fija la tipografía de todos los capítulos (Zilla Slab Bold, color hueso, desgaste ligero). Los pósters de los caps. 1 y 2 llevan aún el título de Gemini.
