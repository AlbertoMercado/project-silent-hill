---
id: cap4/valla-dibujo
capitulo: 4
estado: implementada
pasaje: Valla Dibujo
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha]
lugares: [exterior]
lee_estado: []
escribe_estado: []
salidas: [Campo Abierto, Fuera de Blackwood, Ataque]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Valla Dibujo». Decisiones: D4-11 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha recoge el papel y reconoce el dibujo felino.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha lo desdobla: es el dibujo de Cheshire con rasgos felinos (JUS-01).
- No sabe cómo llegó allí, y el texto no lo explica (D4-11).
- Termina con los caminos de la valla.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar cómo llegó el dibujo o quién lo dibujó.

## Tono
Extrañeza.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (2026-12-18), pulido con él en preparacion-pasaje. Por indicación del autor, la descripción del dibujo es la del cap. 3 (`Cafetería Dibujo`, Capitulo 3/fuente/cafeteria.twee; JUS-01, CHE-02): implementacion decide si la comparte en un fragmento común en vez de copiarla (regla 7). El final lo propuso la IA y lo aceptó el autor: no usa el del cap. 3 («¿De qué conoce él a Cheshire?»), que señalaría quién lo dibujó (Prohibido) y que no vale para quien no vio al chico. Sin variante por haber visto a Cheshire buscando (autor).
Va antes de los caminos de la valla, que no van en el texto.
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha se agacha y recoge el trozo de papel. Está doblado. Con curiosidad y cuidado, lo desdobla y se encuentra con un dibujo que le llama la atención.
La figura que la mira desde el papel no podría ser de nadie más: una chica gótica con una camiseta sin mangas, un pantalón vaquero corto, medias de rayas y unos guantes que le cubren los antebrazos. Cheshire.
Pero no es exactamente ella. Hay algo en el dibujo que la convierte en otra cosa. Entre el pelo le asoman unas orejas puntiagudas, los ojos son rasgados, con las pupilas finas como rendijas, y la sonrisa es un poco demasiado ancha. Es Cheshire, y a la vez es un gato.
Samantha mira a su alrededor: la valla, la hierba, la niebla. No hay nadie. No sabe cómo ha llegado hasta aquí. Dobla el papel con cuidado y lo guarda.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se agacha y recoge el trozo de papel. Está doblado y algo húmedo por la hierba. Con curiosidad y cuidado, lo desdobla y se encuentra con un dibujo que le llama la atención.
La figura que la mira desde el papel no podría ser de nadie más: una chica gótica con una camiseta sin mangas, un pantalón vaquero corto, medias de rayas y unos guantes que le cubren los antebrazos. Cheshire.
Pero no es exactamente ella. Hay algo en el dibujo que la convierte en otra cosa. Entre el pelo le asoman unas orejas puntiagudas, los ojos son rasgados, con las pupilas finas como rendijas, y la sonrisa es un poco demasiado ancha. Es Cheshire, y a la vez es un gato.
Samantha mira a su alrededor: la valla, la hierba, la niebla. No hay nadie. Solo se oye la brisa entre los alambres. No sabe cómo ha llegado hasta aquí. Dobla el papel con cuidado y lo guarda.
**Al final**
`_frag/cap4/caminos` con la tabla de la valla.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «y algo húmedo por la hierba», el papel (tacto; humedad y hierba, detalles permitidos).
- «Solo se oye la brisa entre los alambres» (sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
