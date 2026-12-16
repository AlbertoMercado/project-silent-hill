---
id: cap3/marta/huida
capitulo: 3
estado: implementada
pasaje: Marta Huida
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/hall]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Marta Huida». Decisiones: D-14, D-39 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha esquiva a Marta y escapa.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha consigue esquivar a Marta y salir corriendo; solo funciona una vez (esquema, D-14).
- Vuelve al hall.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Huida» del `.twee`.

## Prohibido
-

## Tono
Huida a la carrera.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Huida» del .twee, sin la primera línea de diálogo de Marta (la escena de la que viene ya acaba con ella hablando; decidido por el autor el 2026-12-05, D1 a), con «los ojos fríos como bisturís» (errata «sus son ojos»), «por la estancia» (empieza en la recepción o en la consulta) y en presente («Se ha librado. De momento.»). Sin variante si Marta lleva la venda (decidido por el autor, D2 a): el texto vale para los dos casos.
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha retrocede un par de pasos, pero antes de poder reaccionar, Marta se abalanza sobre ella, con los ojos fríos como bisturís. Su mano busca de nuevo su muñeca, esa garra implacable que tantas veces la ha reducido a la impotencia.
Pero esta vez, Samantha no lo permite.
Gira el brazo con un movimiento instintivo, brusco, y se libera del agarre. El impulso la hace chocar contra la pared, pero usa ese mismo apoyo para impulsarse hacia adelante.
El sonido de los tacones de Marta se escucha por la estancia, persiguiéndola como un depredador.

(text-colour:red)[Enfermera Marta:] —¡Ven aquí ahora mismo!

Samantha corre sin mirar atrás. El aire le quema los pulmones, las piernas le tiemblan, pero no se detiene. Cada giro, cada sombra en el pasillo parece acecharla, pero sigue corriendo.
Solo cuando dobla una esquina y se interna en la penumbra, escucha cómo los pasos de Marta se alejan en dirección contraria, confundidos por el eco del lugar.
Samantha se apoya contra la pared, jadeante. El corazón golpea en su pecho con tanta fuerza que piensa que podría oírlo la mitad del hospital.
Se ha librado. De momento.

**Enlaces**
- «Volver al hall»: va a `Hall` (ha salido físicamente de la sala; no marca vuelta de sala, D-06).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha retrocede un par de pasos, pero antes de poder reaccionar, Marta se abalanza sobre ella, con los ojos fríos como bisturís. Su mano busca de nuevo su muñeca, esa garra implacable que tantas veces la ha reducido a la impotencia.
Pero esta vez, Samantha no lo permite.
Gira el brazo con un movimiento instintivo, brusco, y se libera del agarre. El impulso la hace chocar contra la pared, pero usa ese mismo apoyo para impulsarse hacia adelante.
El sonido de los tacones de Marta se escucha por la estancia, persiguiéndola como un depredador.

(text-colour:red)[Enfermera Marta:] —¡Ven aquí ahora mismo!

Samantha corre sin mirar atrás. El aire le quema los pulmones, las piernas le tiemblan, pero no se detiene. Cada giro, cada sombra en el pasillo parece acecharla, pero sigue corriendo.
Solo cuando dobla una esquina y se interna en la penumbra, escucha cómo los pasos de Marta se alejan en dirección contraria, confundidos por el eco del lugar. Huele a humedad.
Samantha se apoya contra la pared, jadeante. Está fría contra su espalda. El corazón golpea en su pecho con tanta fuerza que piensa que podría oírlo la mitad del hospital.
Se ha librado. De momento.

**Enlaces**
- «Volver al hall»: va a `Hall` (ha salido físicamente de la sala; no marca vuelta de sala, D-06).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Huele a humedad» (olor del pasillo en penumbra).
- «Está fría contra su espalda» (temperatura de la pared).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
