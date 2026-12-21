---
id: cap4/epilogo
capitulo: 4
estado: implementada
pasaje: Epílogo
aprobacion: 2026-12-21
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
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Sin lugar: una habitación oscura, fuera del exterior (D4-34).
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
<!-- Borrador de la IA (regla «Huecos», T-182) sobre D4-34 (autor), aceptado por él (2026-12-20). Misma estructura que el epílogo del cap. 3 (oscuridad, un sonido, el código, el rótulo). Sin nombrar al chico (JUS-02). «Como si hubiera oído algo», de la IA.
El código se pinta con `_frag/codigo/generar` como en el cap. 3 (`<div class="pagina-libro normas-juego"><h3>…</h3></div>`), y el rótulo con `<span class="titulo">`.
Texto plano: la implementación lo traduce a Harlowe. -->
Oscuridad.
Durante unos segundos no hay nada más. Solo un sonido: el rasgar de un lápiz contra el papel.
Poco a poco, la oscuridad se aclara lo justo para distinguir una habitación pequeña: una mesa y una luz escasa que apenas la alcanza.
En medio, un chico con una sudadera negra y la capucha puesta, inclinado sobre una hoja. El lápiz se mueve a trazos cortos y seguros. Se detiene. Vuelve. Se detiene otra vez.
De repente, el chico se gira, como si hubiera oído algo. Se ajusta la capucha, se levanta y sale andando deprisa, sin llegar a correr.
La hoja se queda sobre la mesa.
Los trazos se cruzan y se superponen, y sin embargo forman algo que se puede leer:
**El código de salida (una sola vez).**
FIN CAPÍTULO 4

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Oscuridad.
Durante unos segundos no hay nada más. Solo un sonido: el rasgar de un lápiz contra el papel.
Poco a poco, la oscuridad se aclara lo justo para distinguir una habitación pequeña: una mesa y una luz escasa que apenas la alcanza. El aire huele a polvo y a grafito.
En medio, un chico con una sudadera negra y la capucha puesta, inclinado sobre una hoja. El lápiz se mueve a trazos cortos y seguros. Se detiene. Vuelve. Se detiene otra vez.
De repente, el chico se gira, como si hubiera oído algo. Se ajusta la capucha, se levanta y sale andando deprisa, sin llegar a correr.
La hoja se queda sobre la mesa.
Los trazos se cruzan y se superponen, y sin embargo forman algo que se puede leer:
**El código de salida (una sola vez).**
FIN CAPÍTULO 4

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «El aire huele a polvo y a grafito» (olor; el lápiz).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
