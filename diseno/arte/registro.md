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
