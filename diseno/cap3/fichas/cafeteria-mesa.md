---
id: cap3/cafeteria/mesa
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: [$estado's inventario (Dibujo, en el enlace)]
salidas: [cap3/cafeteria/dibujo, cap3/cafeteria]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Cafetería Mesa». Decisiones: D-20, D-22; JUS-01 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se acerca a la mesa del chico, que ya no está, y encuentra una hoja de papel.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- No queda ni rastro del chico (esquema).
- Sobre la mesa queda una hoja de papel que le llama la atención (JUS-01).
- Puede coger la hoja (en el enlace, «Dibujo» entra en el inventario; va a `Cafetería Dibujo`) o dejarla (D-20).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Describir ya el dibujo: se ve al cogerla.
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)

## Tono
Curiosidad.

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

