---
id: cap3/recepcion-marta
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: [$estado's cap3's cuchillo]
escribe_estado: []
salidas: [cap3/marta/opciones]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Recepción Marta». Decisiones: D-12, D-28, D-39 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Al salir de la recepción con la llave, Marta vuelve por el ruido y sorprende a Samantha.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha oye pasos que se acercan; Marta vuelve a su puesto y la sorprende con la llave recién cogida (D-28, D-12).
- La causa visible es el ruido de la vitrina (D-28).
- Marta acorrala a Samantha; al final, las opciones de Marta (`_frag/cap3/marta/opciones`, D-39).
- Solo puede ocurrir una vez (D-12).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- MAR-01, MAR-02: el trato de desprecio, la agarra por la muñeca.

## Prohibido
- Que Marta deje ver que conoce a Samantha desde niña (MAR-06, V-5).
- Decir de dónde volvía Marta (D-28).

## Tono
Tensión súbita.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$estado's cap3's cuchillo` es usado (Samantha la hirió antes en la consulta): Marta lleva el brazo vendado (esquema, D-39).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

