---
id: cap3/207/escritorio
capitulo: 3
estado: implementada
pasaje: 207 Escritorio
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hab207]
lee_estado: [$estado's cap3 (habitacion_207, escalera)]
escribe_estado: [en los enlaces: $estado's cap3's habitacion_207, cordura +1 (baño), afinidad (puerta)]
salidas: [cap3/207/cama, cap3/207/bano, _frag/cordura/cambiar, cap3/207/cheshire, cap3/207/ignorar, _frag/afinidad/cambiar, cap3/207/insiste]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «207 Escritorio». Decisiones: D-24, D-40 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha mira el escritorio de la 207.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- El escritorio metálico con su silla (L207-01) y lo que hay sobre él (L207-02).
- No vuelve a `Habitación 207` (decidido por el autor, 2026-12-05, T-088; antes D-40): termina con la llamada de Cheshire y ofrece la cama, el baño (cordura +1), «Acercarse a la puerta» (+10, y −10 si `escalera` es visitada, D-26) e «Ignorar a Cheshire» (−10). Todos los enlaces pasan `habitacion_207` a explorada.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Escritorio 207» del `.twee`.

## Prohibido
-

## Tono
Repaso inquieto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `habitacion_207` sin_explorar (es la primera subescena que mira): Cheshire llama por primera vez, «¿Estás ahí?» (caso 1).
- `habitacion_207` explorada (ya miró otra): Cheshire insiste, con el texto común a las tres subescenas (caso 2; T-088, en `207-insiste`).

## Narración
<!-- Texto del autor (T-060): base, «Escritorio 207» del .twee (diálogo con raya), ajustado a L207-01 (escritorio metálico: «el frío del metal, los pequeños arañazos» en lugar de la madera y sus grietas). Objetos de L207-02: opción b de la DUDA (los aparta y no abre el libro). Caso 2: insistencia común de `207-cama` (T-088). Aprobado por el autor (2026-12-09).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Texto común (los dos casos)**

Samantha se acerca al escritorio con pasos lentos, arrastrando el cansancio.
Agarra la silla y la aparta con un leve chirrido de patas contra el suelo. El sonido rompe el silencio denso de la habitación.
Deja el hueco justo para sentarse y lo hace despacio, como si cada movimiento pesara más que el anterior.
Aparta a un lado el vaso de plástico y el cuaderno de esquinas dobladas. El libro de cuero sigue en el mismo sitio. No lo abre; recuerda demasiado bien lo que dice.
Apoya los codos sobre el escritorio y se lleva las manos a la cabeza.
El polvo que cubre la superficie se adhiere a su piel, y bajo la yema de los dedos siente el frío del metal, los pequeños arañazos que recorren el mueble como venas secas.
(text-colour:yellow)[Samantha:] —Debe haber alguna forma… —murmura, frotándose las sienes con los dedos.
Cierra los ojos unos segundos, intentando pensar, pero las ideas se enredan, dispersas, como si su mente también estuviera encerrada entre esas paredes.
El aire huele a metal, a encierro, a algo rancio que no sabe si proviene del hospital o de ella misma.

**Caso 1. Primera llamada (`habitacion_207` es sin_explorar)**

De pronto, un sonido leve en la puerta corta el hilo de sus pensamientos.
Samantha levanta la vista y mira por encima del hombro.
Nada. La puerta sigue igual, inmóvil, muda.
Entonces lo escucha: una voz suave, familiar, cargada de ironía y ternura a la vez.
(text-colour:purple)[Cheshire: ] —¿Estás ahí?

**Caso 2. Cheshire insiste (`habitacion_207` es explorada)**

Muestra `_frag/cap3/207/insiste` (texto común a las tres subescenas; regla 7).

**Enlaces (los dos casos; todos pasan `habitacion_207` a explorada)**
- «Tumbarse en la cama»: va a `207 Cama`.
- «Ir al baño»: cordura +1 (`_frag/cordura/cambiar`) y va a `207 Baño`.
- «Acercarse a la puerta»: afinidad +10 y, si `escalera` es visitada, −10 (`_frag/afinidad/cambiar`, D-26); va a `207 Cheshire`.
- «Ignorar a Cheshire»: afinidad −10 y va a `207 Ignorar`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común (los dos casos)**

Samantha se acerca al escritorio con pasos lentos, arrastrando el cansancio.
Agarra la silla y la aparta con un leve chirrido de patas contra el suelo. El sonido rompe el silencio denso de la habitación.
Deja el hueco justo para sentarse y lo hace despacio, como si cada movimiento pesara más que el anterior.
Aparta a un lado el vaso de plástico y el cuaderno de esquinas dobladas. El libro de cuero sigue en el mismo sitio. No lo abre; recuerda demasiado bien lo que dice.
Apoya los codos sobre el escritorio y se lleva las manos a la cabeza.
El polvo que cubre la superficie, seco y fino, se adhiere a su piel, y bajo la yema de los dedos siente el frío del metal, los pequeños arañazos que recorren el mueble como venas secas.
(text-colour:yellow)[Samantha:] —Debe haber alguna forma… —murmura, frotándose las sienes con los dedos.
Cierra los ojos unos segundos, intentando pensar, pero las ideas se enredan, dispersas, como si su mente también estuviera encerrada entre esas paredes. Solo el zumbido del fluorescente llena el hueco entre una idea y otra.
El aire huele a metal, a encierro, a algo rancio que no sabe si proviene del hospital o de ella misma.

**Caso 1. Primera llamada (`habitacion_207` es sin_explorar)**

De pronto, un sonido leve en la puerta corta el hilo de sus pensamientos.
Samantha levanta la vista y mira por encima del hombro.
Nada. La puerta sigue igual, inmóvil, muda.
Entonces lo escucha: una voz suave, familiar, cargada de ironía y ternura a la vez.
(text-colour:purple)[Cheshire: ] —¿Estás ahí?

**Caso 2. Cheshire insiste (`habitacion_207` es explorada)**

Muestra `_frag/cap3/207/insiste` (texto común a las tres subescenas; regla 7).

**Enlaces (los dos casos; todos pasan `habitacion_207` a explorada)**
- «Tumbarse en la cama»: va a `207 Cama`.
- «Ir al baño»: cordura +1 (`_frag/cordura/cambiar`) y va a `207 Baño`.
- «Acercarse a la puerta»: afinidad +10 y, si `escalera` es visitada, −10 (`_frag/afinidad/cambiar`, D-26); va a `207 Cheshire`.
- «Ignorar a Cheshire»: afinidad −10 y va a `207 Ignorar`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «seco y fino», en el polvo de la superficie (tacto).
- «Solo el zumbido del fluorescente llena el hueco entre una idea y otra» (sonido; HOS-05, el fluorescente ya sale en `207 Cama` e `207 Ignorar`).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
