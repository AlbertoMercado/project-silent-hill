---
id: cap3/marta/defensa
capitulo: 3
estado: implementada
pasaje: Marta Defensa
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Marta Defensa». Decisiones: D-29, D-39; M-15, SAM-13 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se defiende de Marta con el cuchillo, la hiere en el brazo y huye; en su propio brazo aparece la misma herida.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha se defiende con el cuchillo, hiere a Marta en el brazo y sale corriendo (esquema).
- En el antebrazo derecho de Samantha se abre una herida idéntica y fresca a la que le ha hecho a Marta; nunca se explica (D-29, M-15, SAM-13).
- Samantha conserva el cuchillo.
- Vuelve al hall.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Defensa» del `.twee`.

## Prohibido
- Explicar las incoherencias del lugar o de las heridas (M-07)
- Describir con regodeo la herida (N8).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Violencia breve seguida de desconcierto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Defensa» del .twee, con «murmura» (errata), «por la estancia», «que le ha hecho», punto tras «Sale corriendo» y el corte en el «antebrazo» (casa con la venda de `Recepción Marta` y `Expediente Completo` y con SAM-13). Enlace «Apartarse de la pared» (decidido por el autor el 2026-12-05): el texto ya la deja en el hall, así que no dice «Volver al hall».
Sin variantes: vale como primer o segundo encuentro.
Texto plano: la implementación lo traduce a Harlowe (diálogos con el formato que use el capítulo). Los cambios de estado ya van en el enlace de las opciones (D-13, D-26). -->
Marta avanza hacia ella con pasos firmes, los labios apretados en una mueca de fastidio.
Samantha retrocede, temblando. Sus dedos se deslizan por la cintura hasta sentir el frío del metal.
Saca el cuchillo.
El brillo apagado del filo hace que Marta se detenga unos segundos, arqueando una ceja.

(text-colour:red)[Enfermera Marta:] —¿De dónde has sacado eso? —pregunta con tono de incredulidad y desprecio.

Samantha no responde. Su respiración entrecortada es lo único que llena el silencio. Sujeta el cuchillo con ambas manos, temblorosas, pero con la punta siempre hacia adelante.

(text-colour:red)[Enfermera Marta:] —No sabes lo que estás haciendo… —murmura, avanzando un paso más.

De pronto, la enfermera se abalanza sobre ella.
El instinto se impone. Samantha da un paso lateral y lanza un movimiento horizontal con el cuchillo. El filo roza la piel de Marta, abriéndole un corte superficial en el antebrazo.
El grito de la enfermera resuena por la estancia.
Samantha, con los ojos muy abiertos, no espera a ver más. Sale corriendo. El eco de sus pasos se mezcla con la respiración agitada y el sonido distante de la maldición de Marta.
Cuando llega al hall principal, se detiene, apoyándose contra la pared. Se lleva la mano al brazo derecho, y entonces siente un dolor punzante que no había estado ahí antes.
Mira.
Una línea roja, idéntica a la herida que le ha hecho a Marta, se abre en su propia piel.
Su respiración se acelera aún más. El cuchillo tiembla en su mano.

(text-colour:yellow)[Samantha:] —¿Qué… qué me está pasando…?

El filo sigue manchado. Y ahora, también, lo está ella.

**Enlaces**
- «Apartarse de la pared»: va a `Hall` (ya está en el hall; no marca vuelta de sala, D-06).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Marta avanza hacia ella con pasos firmes, los labios apretados en una mueca de fastidio.
Samantha retrocede, temblando. Sus dedos se deslizan por la cintura hasta sentir el frío del metal.
Saca el cuchillo.
El brillo apagado del filo hace que Marta se detenga unos segundos, arqueando una ceja.

(text-colour:red)[Enfermera Marta:] —¿De dónde has sacado eso? —pregunta con tono de incredulidad y desprecio.

Samantha no responde. Su respiración entrecortada es lo único que llena el silencio. Sujeta el cuchillo con ambas manos, temblorosas, pero con la punta siempre hacia adelante.

(text-colour:red)[Enfermera Marta:] —No sabes lo que estás haciendo… —murmura, avanzando un paso más.

De pronto, la enfermera se abalanza sobre ella.
El instinto se impone. Samantha da un paso lateral y lanza un movimiento horizontal con el cuchillo. El filo roza la piel de Marta, abriéndole un corte superficial en el antebrazo.
El grito de la enfermera resuena por la estancia.
Samantha, con los ojos muy abiertos, no espera a ver más. Sale corriendo. El eco de sus pasos se mezcla con la respiración agitada y el sonido distante de la maldición de Marta.
Cuando llega al hall principal, se detiene, apoyándose contra la pared. Huele a desinfectante. Se lleva la mano al brazo derecho, y entonces siente un dolor punzante que no había estado ahí antes.
Mira.
Una línea roja, idéntica a la herida que le ha hecho a Marta, se abre en su propia piel.
Su respiración se acelera aún más. El cuchillo tiembla en su mano.

(text-colour:yellow)[Samantha:] —¿Qué… qué me está pasando…?

El filo sigue manchado. Y ahora, también, lo está ella.

**Enlaces**
- «Apartarse de la pared»: va a `Hall` (ya está en el hall; no marca vuelta de sala, D-06).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Huele a desinfectante» (olor del hall; HOS-05).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
