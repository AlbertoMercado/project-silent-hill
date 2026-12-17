---
id: cap4/epilogo
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [justin]
lugares: []
lee_estado: [c4 (dibujo, sombra, valla, discusion, charlas, mirador), $estado's registro, $estado's verdad]
escribe_estado: [$codigo_final (con _frag/codigo/generar)]
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Epílogo». Decisiones: D4-31, D4-32, D4-33, D4-34; M-04 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
En una habitación oscura, el chico de la sudadera termina un dibujo y se va: el dibujo es el código de salida.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiqueta `no-hud`. Samantha no está en la escena.
- Una habitación oscura; el silencio solo lo rompe el rasgar de un lápiz contra el papel (autor).
- En medio, un chico con sudadera negra y la capucha puesta (JUS-01), inclinado sobre una hoja; el lápiz se mueve a trazos.
- De repente se gira, se ajusta la capucha y sale andando deprisa, sin llegar a correr, y deja el dibujo sobre la mesa.
- **El dibujo es el código:** los trazos forman el código de salida entero, en texto legible, una sola vez, con los «_», tal como lo genera `_frag/codigo/generar` (M-04; registro de D4-32, PALABRA de D4-33). La narración describe el dibujo, no explica las piezas.
- Rótulo de fin de capítulo, como los anteriores.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- La habitación, la mesa, la hoja, el lápiz, la luz escasa; el sonido del lápiz.

## Prohibido
- Nombrar al chico (JUS-02) o decir quién es o adónde va.
- Explicar las piezas del código.
- Que la escena dependa del recorrido: es la misma para todos.

## Tono
Silencio, intimidad y una urgencia sin explicar.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna en la escena; el código cambia con el estado.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
