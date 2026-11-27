---
id: cap3/recapitulacion
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [cheshire]
lugares: []
lee_estado: [$codigo]
escribe_estado: [$codigo (en el enlace, con _frag/codigo/comprobar)]
salidas: [_frag/codigo/comprobar, Comprobación del código]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Recapitulación». Decisiones: D-01, D-32, D-46 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Ruptura de la cuarta pared: Cheshire, en la oscuridad, pide al lector la clave con la que terminó el capítulo 2.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es la primera pantalla del capítulo, tras el aviso de contenido (etiquetas `inicio-capitulo`, `pedir-codigo` y `no-hud`).
- Cheshire aparece en una oscuridad y pide «la clave», como entre capítulos (CHE-08); habla al lector, no a Samantha.
- Hay un campo de texto para escribir el código y un enlace para enviarlo, que lleva a `Comprobación del código` (D-32).
- La reacción al código no está aquí: es común (T-054).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: el texto de «Recapitulación» del `.twee`.
- El tono de Cheshire de CHE-06 (ironía, preguntas, frases abiertas).

## Prohibido
- Decir qué clave es o dar pistas: eso solo lo hacen las reacciones comunes desde el tercer fallo (D-32).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Juguetón e inquietante; la cuarta pared rota como en el final de los caps. 1 y 2.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

