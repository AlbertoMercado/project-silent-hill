---
id: cap4/epilogo
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (cheshire, sombra, dibujo, valla, discusion, charlas, mirador), $estado's registro, $estado's verdad, inventario]
escribe_estado: [$codigo_final (con _frag/codigo/generar)]
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Epílogo». Decisiones: D4-31, D4-32, D4-33; M-04 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha entra en la mansión, y el código de salida aparece en la escena.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiqueta `no-hud`.
- La entrada en la mansión: sola, con Cheshire, tras la huida con Cheshire o tras la persecución.
- Al final, el código de salida, una sola vez, completo, en texto legible y dentro de la ficción (M-04), con `_frag/codigo/generar` (registro de D4-32, PALABRA de D4-33). El soporte es DUDA-2.
- Rótulo de fin de capítulo, como los anteriores.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar las piezas del código.
- Describir el interior de la mansión más allá del umbral (es el cap. 5).

## Tono
Umbral y alivio inquieto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`c4's sombra` y `c4's cheshire`.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
