---
id: cap3/207/cama
capitulo: 3
estado: implementada
pasaje: 207 Cama
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hab207]
lee_estado: [$estado's cap3 (habitacion_207, escalera)]
escribe_estado: [en los enlaces: $estado's cap3's habitacion_207, cordura +1 (baño), afinidad (puerta)]
salidas: [cap3/207/escritorio, cap3/207/bano, _frag/cordura/cambiar, cap3/207/cheshire, cap3/207/ignorar, _frag/afinidad/cambiar, cap3/207/insiste]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «207 Cama». Decisiones: D-24, D-40 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se sienta en la cama de la 207.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La cama individual con el colchón hundido (L207-01).
- No vuelve a `Habitación 207` (decidido por el autor, 2026-12-05, T-088; antes D-40): termina con la llamada de Cheshire y ofrece el escritorio, el baño (cordura +1), «Acercarse a la puerta» (+10, y −10 si `escalera` es visitada, D-26) e «Ignorar a Cheshire» (−10). Todos los enlaces pasan `habitacion_207` a explorada.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Cama» del `.twee`.

## Prohibido
-

## Tono
Agotamiento.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `habitacion_207` sin_explorar (es la primera subescena que mira): Cheshire llama por primera vez, «¿Estás ahí?» (caso 1).
- `habitacion_207` explorada (ya miró otra): Cheshire insiste, con el texto común a las tres subescenas (caso 2; T-088).

## Narración
<!-- Texto del autor (T-060): base, «Cama» del .twee (diálogo con raya). Caso 2: la insistencia de Cheshire, ahora en `207-insiste` (T-091), aprobada por el autor tal cual (2026-12-05). Enlace «Ignorar a Cheshire», como el .twee (decidido por el autor).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Texto común (los dos casos)**

Samantha se acerca a la cama como si las piernas le pesaran. Cada paso arrastra la resignación de saber que está encerrada, sin salida posible.
El colchón hundido la recibe con un crujido leve cuando se sienta en el borde. Por un instante, solo escucha su respiración y el golpeteo suave del corazón en las sienes.
Al cabo de unos segundos, se deja caer hacia atrás, quedando boca arriba, mirando el techo gris.
Coloca una mano sobre la frente y cierra los ojos. El aire estancado de la habitación parece aplastarla, y el silencio le recuerda el peso de todo lo que ha intentado negar.
Las sombras del techo se deforman con la luz mortecina del fluorescente, dibujando formas que parecen moverse lentamente, casi con vida propia.
Por un momento, Samantha se permite no pensar. Solo existir allí, inmóvil, escuchando el leve zumbido eléctrico que llena el vacío.

**Caso 1. Primera llamada (`habitacion_207` es sin_explorar)**

Entonces, un pequeño ruido en la puerta la sobresalta.
El cerrojo no se mueve, pero algo al otro lado roza el metal, como si alguien pasara la uña sobre él.
Una voz familiar, suave y burlona, atraviesa el silencio:
(text-colour:purple)[Cheshire: ] —¿Estás ahí?

**Caso 2. Cheshire insiste (`habitacion_207` es explorada)**

Muestra `_frag/cap3/207/insiste` (texto común a las tres subescenas; regla 7).

**Enlaces (los dos casos; todos pasan `habitacion_207` a explorada)**
- «Inspeccionar el escritorio»: va a `207 Escritorio`.
- «Ir al baño»: cordura +1 (`_frag/cordura/cambiar`) y va a `207 Baño`.
- «Acercarse a la puerta»: afinidad +10 y, si `escalera` es visitada, −10 (`_frag/afinidad/cambiar`, D-26); va a `207 Cheshire`.
- «Ignorar a Cheshire»: afinidad −10 y va a `207 Ignorar`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común (los dos casos)**

Samantha se acerca a la cama como si las piernas le pesaran. Cada paso arrastra la resignación de saber que está encerrada, sin salida posible.
El colchón hundido la recibe con un crujido leve cuando se sienta en el borde. La tela áspera del colchón le roza las palmas. Por un instante, solo escucha su respiración y el golpeteo suave del corazón en las sienes.
Al cabo de unos segundos, se deja caer hacia atrás, quedando boca arriba, mirando el techo gris.
Coloca una mano sobre la frente y cierra los ojos. El aire estancado de la habitación, húmedo y pesado, parece aplastarla, y el silencio le recuerda el peso de todo lo que ha intentado negar.
Las sombras del techo se deforman con la luz mortecina del fluorescente, dibujando formas que parecen moverse lentamente, casi con vida propia.
Por un momento, Samantha se permite no pensar. Solo existir allí, inmóvil, escuchando el leve zumbido eléctrico que llena el vacío.

**Caso 1. Primera llamada (`habitacion_207` es sin_explorar)**

Entonces, un pequeño ruido en la puerta la sobresalta.
El cerrojo no se mueve, pero algo al otro lado roza el metal, como si alguien pasara la uña sobre él.
Una voz familiar, suave y burlona, atraviesa el silencio:
(text-colour:purple)[Cheshire: ] —¿Estás ahí?

**Caso 2. Cheshire insiste (`habitacion_207` es explorada)**

Muestra `_frag/cap3/207/insiste` (texto común a las tres subescenas; regla 7).

**Enlaces (los dos casos; todos pasan `habitacion_207` a explorada)**
- «Inspeccionar el escritorio»: va a `207 Escritorio`.
- «Ir al baño»: cordura +1 (`_frag/cordura/cambiar`) y va a `207 Baño`.
- «Acercarse a la puerta»: afinidad +10 y, si `escalera` es visitada, −10 (`_frag/afinidad/cambiar`, D-26); va a `207 Cheshire`.
- «Ignorar a Cheshire»: afinidad −10 y va a `207 Ignorar`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «La tela áspera del colchón le roza las palmas» (tacto; el colchón de L207-01).
- «húmedo y pesado», en el aire estancado (tacto; L207-04).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
