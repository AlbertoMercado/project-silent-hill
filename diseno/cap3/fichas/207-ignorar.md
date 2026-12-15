---
id: cap3/207/ignorar
capitulo: 3
estado: implementada
pasaje: 207 Ignorar
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, cheshire]
lugares: [hab207]
lee_estado: []
escribe_estado: [$estado's cap3's cheshire_207 (en el enlace de volver al hall)]
salidas: [cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «207 Ignorar». Decisiones: D-26, D-40 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha ignora a Cheshire; Cheshire se va y deja la puerta abierta.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha no responde a la llamada (D-26).
- Cheshire llama, se va y deja la puerta abierta; no hay diálogo ni reproche (D-26).
- Samantha sale y vuelve al hall (esquema).
- La afinidad −10 de ignorarla va en el enlace de la subescena que trae aquí, no en este pasaje (D-26, T-088).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Ignorar» del `.twee` (golpes, «¿Hola?», «Sé que me oyes…», el cerrojo que se abre).

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Un diálogo con Cheshire.

## Tono
Silencio tenso.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Ignorar» del .twee (diálogo con raya; «la pintura desconchada del marco», porque la puerta es de metal, L207-01). El .twee se corta en «Sé que me oyes…»: el final es un borrador desde los hechos de la ficha (Cheshire se va y deja la puerta abierta), con un suspiro como única reacción (opción a de la DUDA, sin diálogo ni reproche). Aprobado por el autor (2026-12-09).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha se gira hacia la puerta, de donde proviene aquella voz tan inconfundible.
Durante un instante siente el impulso de acercarse, pero algo dentro de ella —cansancio, miedo o simple resignación— la detiene.
Permanece inmóvil, observando la pintura desconchada del marco, como si esperara que la puerta respondiera por sí sola.

(text-colour:purple)[Cheshire: ] —¿Hola?

La voz resuena otra vez, suave, casi juguetona, seguida de tres golpes secos.
Samantha no contesta.
El eco de los nudillos rebota en las paredes y se disuelve en el silencio.
Por unos segundos, solo se oye el zumbido eléctrico del fluorescente, ese sonido que se clava en la cabeza cuando todo lo demás calla.
Cheshire insiste, esta vez más cerca, como si hablara desde el otro lado del pensamiento.

(text-colour:purple)[Cheshire: ] —Sé que me oyes…

Samantha aprieta los labios. No se mueve.
Durante un largo instante, nada. Luego, un suspiro al otro lado de la puerta, largo, exagerado.
Unos pasos ligeros se alejan por el pasillo, hasta que el silencio vuelve a tragárselo todo.
Samantha suelta el aire que no sabía que estaba conteniendo.
Entonces, un chasquido metálico.
El cerrojo se descorre solo, despacio, y la puerta se entreabre apenas un palmo, con un quejido de bisagras.
Al otro lado, el pasillo espera en penumbra. Vacío.
Samantha se queda mirando la rendija un buen rato, sin entender. Después se acerca, con el corazón golpeándole en el pecho, y se asoma. Nadie. Solo el zumbido de los fluorescentes y el olor a desinfectante.
Sea como sea, no piensa desaprovecharlo.
**Enlace**
- «Volver al hall»: va a `Hall` (Samantha sale de la habitación, T-084).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se gira hacia la puerta, de donde proviene aquella voz tan inconfundible.
Durante un instante siente el impulso de acercarse, pero algo dentro de ella —cansancio, miedo o simple resignación— la detiene.
Permanece inmóvil, observando la pintura desconchada del marco, como si esperara que la puerta respondiera por sí sola.

(text-colour:purple)[Cheshire: ] —¿Hola?

La voz resuena otra vez, suave, casi juguetona, seguida de tres golpes secos.
Samantha no contesta.
El eco de los nudillos rebota en las paredes y se disuelve en el silencio.
Por unos segundos, solo se oye el zumbido eléctrico del fluorescente, ese sonido que se clava en la cabeza cuando todo lo demás calla.
Cheshire insiste, esta vez más cerca, como si hablara desde el otro lado del pensamiento.

(text-colour:purple)[Cheshire: ] —Sé que me oyes…

Samantha aprieta los labios. No se mueve. Nota el aire frío en la nuca.
Durante un largo instante, nada. Luego, un suspiro al otro lado de la puerta, largo, exagerado.
Unos pasos ligeros, amortiguados por el metal de la puerta, se alejan por el pasillo, hasta que el silencio vuelve a tragárselo todo.
Samantha suelta el aire que no sabía que estaba conteniendo.
Entonces, un chasquido metálico.
El cerrojo se descorre solo, despacio, y la puerta se entreabre apenas un palmo, con un quejido de bisagras.
Al otro lado, el pasillo espera en penumbra. Vacío.
Samantha se queda mirando la rendija un buen rato, sin entender. Después se acerca, con el corazón golpeándole en el pecho, y se asoma. Nadie. Solo el zumbido de los fluorescentes y el olor a desinfectante.
Sea como sea, no piensa desaprovecharlo.
**Enlace**
- «Volver al hall»: va a `Hall` (Samantha sale de la habitación, T-084).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Nota el aire frío en la nuca» (temperatura).
- «amortiguados por el metal de la puerta», en los pasos que se alejan (sonido; puerta de metal, L207-01).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
