---
id: cap3/expediente/completo
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: [$estado's cap3's cuchillo]
escribe_estado: []
salidas: [_frag/verdad/reaccion, cap3/marta/opciones]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Expediente Completo». Decisiones: V-3, V-4, D-15, D-39, D-44 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha termina de leer su expediente, se mira los brazos, y Marta la descubre.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha acaba de leer su expediente completo (V-3).
- Muestra la reacción del fragmento 1 (`_frag/verdad/reaccion`, común: los brazos y las cicatrices o la piel limpia, V-4, T-049); no se escribe aquí.
- La enfermera Marta aparece y la descubre (esquema, V-3).
- Al final, las opciones de Marta (`_frag/cap3/marta/opciones`, D-39).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Expediente Completo» del `.twee`, sin la parte de las cicatrices (va en la reacción común).

## Prohibido
- Que Marta deje ver que conoce a Samantha desde niña (MAR-06, V-5).
- Repetir el texto de la reacción común.

## Tono
Conmoción y, de golpe, peligro.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$estado's cap3's cuchillo` es usado (la hirió antes en la recepción): Marta lleva el brazo vendado (esquema, D-39).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

