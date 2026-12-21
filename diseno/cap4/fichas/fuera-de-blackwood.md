---
id: cap4/fuera-de-blackwood
capitulo: 4
estado: implementada
pasaje: Fuera de Blackwood
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (lugares, fase, cheshire)]
escribe_estado: []
salidas: [Campo Abierto, Valla Rota, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Fuera de Blackwood». Decisiones: D4-01, D4-03 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha vuelve a la puerta de Blackwood por fuera: el edificio cerrado detrás, nada más.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- Blackwood a la espalda, la puerta cerrada. No se puede volver a entrar. (Sin «la tapia»: en el canon los muros altos son del patio, HOS-04; el autor la quita, 2026-12-18.)
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).

## Tono
Opresivo, el hospital como algo que no suelta.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Primera visita o repetida (`lugares`): un solo texto para las dos. Con o sin Cheshire (`cheshire`): una frase más si la acompaña. En la cuenta, lo que muestre `_frag/cap4/llegada`. **En la persecución, solo una línea de ubicación** (caso «Persecución» de «Narración»), `_frag/cap4/llegada` y los caminos (autor, 2026-12-18 y 2026-12-20; D4-27).

## Narración
<!-- Texto del autor (2026-12-18), pulido con él en preparacion-pasaje: ortografía, «la puerta principal sigue cerrada» (vale para la primera visita de quien salió por el patio), «entrada del hospital» (no confundir con «Fachada», la de la mansión) y, aceptada por el autor, la frase de las luces de la mansión (D4-09). Cheshire tarareando: CHE-06.
Va después de `_frag/cap4/llegada`; los caminos y la charla, al final, no van en el texto. En la persecución solo se muestra su línea de ubicación (ver «Variantes»).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
Samantha camina sin prestar mucha atención. El anochecer la envuelve mientras se lleva las manos a la boca y suspira sobre ellas para calentarse las palmas; luego se frota los brazos.
**Solo si Cheshire la acompaña (estado `acompana`):**
A su lado, Cheshire avanza dando pequeños saltos y tarareando una melodía, como si no notara el frío que siente Samantha.
**Siempre:**
Sus pasos acaban llevándola hasta la entrada del hospital. Allí, la puerta principal sigue cerrada. Samantha mira a su alrededor. Por un momento camina hacia la puerta, pero se detiene. No hay nada que la haga volver allí, piensa mientras se da la vuelta. En lo alto de la colina, las luces siguen brillando entre la niebla.
**Persecución (solo esto; propuesta de la IA aceptada por el autor, 2026-12-20)**
La puerta del hospital, cerrada a su espalda.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar**
`_frag/cap4/llegada`.
Samantha camina sin prestar mucha atención. El anochecer la envuelve mientras se lleva las manos a la boca y suspira sobre ellas para calentarse las palmas; el aliento se le escapa en una nube blanca. Luego se frota los brazos.
*Con Cheshire:* A su lado, Cheshire avanza dando pequeños saltos y tarareando una melodía, como si no notara el frío que siente Samantha.
Sus pasos acaban llevándola hasta la entrada del hospital. Allí, la puerta principal sigue cerrada. Samantha mira a su alrededor. Por un momento camina hacia la puerta, pero se detiene. Por las rendijas parece escaparse un olor a desinfectante. No hay nada que la haga volver allí, piensa mientras se da la vuelta. En lo alto de la colina, las luces siguen brillando entre la niebla.
**Persecución (solo esto)**
La puerta del hospital, cerrada a su espalda.
**Al final**
`_frag/cap4/caminos` y `_frag/cap4/charla`.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «el aliento se le escapa en una nube blanca» (temperatura; el frío, detalle permitido).
- «Por las rendijas parece escaparse un olor a desinfectante» (olor; el del hospital, `bible/estilo.md`; «parece»: no confirma que sea real, regla 4).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
