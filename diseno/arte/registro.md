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

### Valerie Anime Style v1.0
Generado con `python3 tools/prompt_arte.py --estilo anime --personajes valerie --escena "Character presentation: Valerie alone, full body, standing in a relaxed but proud pose, one hand holding a closed book against her side, looking at the viewer with cool disdain." --encuadre "Vertical 2:3, full figure from head to shoes, centred, plain dark background with a soft vignette and no scenery."`, con la ficha y `estilo.md` de ese día. Original de Gemini en WebP, 832×1248, guardado en PNG.

### Derek Anime Style v1.0
Generado con `python3 tools/prompt_arte.py --estilo anime --personajes derek --escena "Character presentation: Derek alone, full body, standing with his weight on one leg, fists loosely clenched, shoulders tense, as if he has just stopped running and wants to start again; a light sheen of sweat, intense and impatient look at the viewer." --encuadre "Vertical 2:3, full figure from head to shoes, centred, plain dark background with a soft vignette and no scenery."`, más la frase «Use the attached image only as a style reference. Do not copy the character.» al final. Original de Gemini en WebP, 832×1248, guardado en PNG.
