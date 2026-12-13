---
id: cap3/207/bano
capitulo: 3
estado: implementada
pasaje: 207 Baño
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hab207]
lee_estado: [$estado's cap3 (habitacion_207, escalera)]
escribe_estado: [en los enlaces: $estado's cap3's habitacion_207, afinidad (puerta)]
salidas: [cap3/207/cama, cap3/207/escritorio, cap3/207/cheshire, cap3/207/ignorar, _frag/afinidad/cambiar, cap3/207/insiste]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «207 Baño». Decisiones: D-24, D-40, S-2 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se refresca en el baño de la 207 y se calma un poco.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- El baño lateral de la 207 (L207-01).
- Le sirve para recuperarse tras el encierro: la cordura ya ha subido +1 en el enlace (S-2).
- No vuelve a `Habitación 207` (decidido por el autor, 2026-12-05, T-088; antes D-40): termina con la llamada de Cheshire y ofrece la cama, el escritorio, «Acercarse a la puerta» (+10, y −10 si `escalera` es visitada, D-26) e «Ignorar a Cheshire» (−10). Todos los enlaces pasan `habitacion_207` a explorada. La cordura +1 está en los enlaces que llevan aquí, no en este pasaje.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Baño» del `.twee`.

## Prohibido
- Anomalías en el espejo: el recurso ya se usó (HOS-07, H-05).

## Tono
Respiro.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `habitacion_207` sin_explorar (es la primera subescena que mira): Cheshire llama por primera vez, «¿Estás ahí?» (caso 1).
- `habitacion_207` explorada (ya miró otra): Cheshire insiste, con el texto común a las tres subescenas (caso 2; T-088, en `207-insiste`).
- Sin variante por la herida del antebrazo, como la cama y el escritorio (decidido por el autor, 2026-12-09).

## Narración
<!-- Texto del autor (T-060): base, «Baño» del .twee (diálogo con raya). Sin anomalía en el espejo («el espejo le devuelve un gesto agotado», no «la observa»); «la penumbra» en lugar de «oscuridad» (el fluorescente está encendido). Sin variante por la herida (opción a de la DUDA). Caso 2: insistencia común de `207-cama` (T-088). Aprobado por el autor (2026-12-09).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Texto común (los dos casos)**

Samantha se acerca al pequeño baño y empuja la puerta con la palma.
El chirrido de las bisagras resuena en el silencio, y una ráfaga de aire húmedo la envuelve.
El espacio es tan estrecho que casi puede tocar las paredes con ambos brazos.
El lavabo, manchado por el óxido y el tiempo, la espera bajo el parpadeo errático de una bombilla amarillenta.
Samantha se apoya sobre el borde frío del lavabo y baja la cabeza unos segundos.
El agua atrapada en la tubería emite un gorgoteo sordo, como si algo respirara ahí dentro.
Cuando levanta la vista, el espejo le devuelve un gesto agotado, los ojos sin brillo, el rostro resignado a quedarse allí para siempre.
Aprieta el puño y golpea el lavabo; el leve impacto hace vibrar el espejo.
El sonido se apaga rápido, absorbido por las paredes.
Entonces abre el grifo: el agua sale tibia, sucia al principio, y se echa un poco en la cara.
El contacto la despierta.
Se incorpora, respira hondo y vuelve a mirarse en el reflejo. Esta vez, hay algo distinto en su mirada: determinación.

**Caso 1. Primera llamada (`habitacion_207` es sin_explorar)**

De repente, un ruido a su espalda la hace tensarse.
Un leve crujido, como si algo rozara el suelo en la habitación.
Samantha gira la cabeza por encima del hombro, con un pequeño sobresalto.
Nada. Solo la penumbra y la cama vacía al fondo.
Está a punto de convencerse de que se lo ha imaginado cuando el ruido vuelve, más claro, seguido de una voz que la atraviesa como un escalofrío.
(text-colour:purple)[Cheshire: ] —¿Estás ahí?

**Caso 2. Cheshire insiste (`habitacion_207` es explorada)**

Muestra `_frag/cap3/207/insiste` (texto común a las tres subescenas; regla 7).

**Enlaces (los dos casos; todos pasan `habitacion_207` a explorada)**
- «Tumbarse en la cama»: va a `207 Cama`.
- «Inspeccionar el escritorio»: va a `207 Escritorio`.
- «Acercarse a la puerta»: afinidad +10 y, si `escalera` es visitada, −10 (`_frag/afinidad/cambiar`, D-26); va a `207 Cheshire`.
- «Ignorar a Cheshire»: afinidad −10 y va a `207 Ignorar`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común (los dos casos)**

Samantha se acerca al pequeño baño y empuja la puerta con la palma.
El chirrido de las bisagras resuena en el silencio, y una ráfaga de aire húmedo, con olor a óxido, la envuelve.
El espacio es tan estrecho que casi puede tocar las paredes con ambos brazos.
El lavabo, manchado por el óxido y el tiempo, la espera bajo el parpadeo errático de una bombilla amarillenta.
Samantha se apoya sobre el borde frío del lavabo y baja la cabeza unos segundos.
El agua atrapada en la tubería emite un gorgoteo sordo, como si algo respirara ahí dentro.
Cuando levanta la vista, el espejo le devuelve un gesto agotado, los ojos sin brillo, el rostro resignado a quedarse allí para siempre.
Aprieta el puño y golpea el lavabo; el leve impacto hace vibrar el espejo.
El sonido se apaga rápido, absorbido por las paredes.
Entonces abre el grifo: el agua sale tibia, sucia al principio, y se echa un poco en la cara.
El contacto la despierta. Las gotas le resbalan por el cuello, frías ya.
Se incorpora, respira hondo y vuelve a mirarse en el reflejo. Esta vez, hay algo distinto en su mirada: determinación.

**Caso 1. Primera llamada (`habitacion_207` es sin_explorar)**

De repente, un ruido a su espalda la hace tensarse.
Un leve crujido, como si algo rozara el suelo en la habitación.
Samantha gira la cabeza por encima del hombro, con un pequeño sobresalto.
Nada. Solo la penumbra y la cama vacía al fondo.
Está a punto de convencerse de que se lo ha imaginado cuando el ruido vuelve, más claro, seguido de una voz que la atraviesa como un escalofrío.
(text-colour:purple)[Cheshire: ] —¿Estás ahí?

**Caso 2. Cheshire insiste (`habitacion_207` es explorada)**

Muestra `_frag/cap3/207/insiste` (texto común a las tres subescenas; regla 7).

**Enlaces (los dos casos; todos pasan `habitacion_207` a explorada)**
- «Tumbarse en la cama»: va a `207 Cama`.
- «Inspeccionar el escritorio»: va a `207 Escritorio`.
- «Acercarse a la puerta»: afinidad +10 y, si `escalera` es visitada, −10 (`_frag/afinidad/cambiar`, D-26); va a `207 Cheshire`.
- «Ignorar a Cheshire»: afinidad −10 y va a `207 Ignorar`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «con olor a óxido», en la ráfaga de aire húmedo (olor; L207-04 y el óxido del lavabo).
- «Las gotas le resbalan por el cuello, frías ya» (tacto y temperatura).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
