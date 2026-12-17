---
id: cap4/mansion
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (cheshire, sombra)]
escribe_estado: []
salidas: [Epílogo]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Mansión». Decisiones: D4-34 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha cruza la puerta de la mansión.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La entrada, según cómo llega: **sola** (tras dudar ante la fachada), **con Cheshire** (que va delante hacia la puerta), **tras la huida con Cheshire** (sin aliento, Cheshire tirando de ella) o **tras la persecución** (sola, huyendo de la mujer).
- Una o dos frases al cruzar el umbral: la puerta, el interior en penumbra, el silencio de fuera.
- Enlace → `Epílogo`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Describir el interior de la mansión más allá del umbral (es el cap. 5).
- Explicar qué es la mansión.
- Números de cordura o de afinidad en el texto (D-27).

## Tono
Umbral; alivio inquieto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`c4's sombra` (persecucion o no) y `c4's cheshire` (acompana o no).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
