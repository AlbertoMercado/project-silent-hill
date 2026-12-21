---
id: cap4/lago
capitulo: 4
estado: implementada
pasaje: Lago
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (lago, cheshire, fase, pasos), cordura, afinidad]
escribe_estado: [en el enlace «Beber»: cordura +1, c4 (lago, pasos)]
salidas: [Campo Abierto, Fachada, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Lago». Decisiones: D4-16, D4-22, D4-23 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Un pequeño lago de agua quieta donde Samantha puede tomarse un respiro y beber.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- Agua quieta, un respiro.
- Enlace «Beber» si `lago` es sin_beber y no hay persecución: cordura +1 (hasta 4) y `lago` bebido, en el enlace; en la cuenta gasta un paso y muestra su indicio; si es el cuarto, termina con un enlace a `Ataque`.
- **Con Cheshire:** `_frag/cap4/lago/cheshire` (comentario según el tramo). Sin pullita (D4-16).
- **En la cuenta:** además del indicio, `_frag/cap4/lago/reflejo`.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que el agua «diga la verdad» o explique algo (N1, H-02).

## Tono
Calma breve.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Un solo texto para todas las visitas. Tras «Beber» (`lago` bebido), la línea de beber. Con Cheshire, `_frag/cap4/lago/cheshire`. En la cuenta, el indicio y `_frag/cap4/lago/reflejo`. **En la persecución, solo una línea de ubicación** (autor, 2026-12-20; D4-27).

## Narración
<!-- Borrador de la IA a petición del autor (regla «Huecos», T-182), aceptado por él (2026-12-20). EXT-06 (agua quieta, un respiro). El sendero que sube a la fachada es la pista del camino (D4-09). Lo que muestran los fragmentos (Cheshire, el reflejo, el indicio de la cuenta), el enlace «Beber», los caminos y la charla no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Siempre (salvo en la persecución)**
El sendero baja entre la hierba hasta un pequeño lago. El agua está tan quieta que parece un espejo, y la niebla flota sobre ella sin llegar a rozarla. Todo está en silencio. Samantha se acerca a la orilla y, durante un momento, se permite respirar despacio. Al otro lado, un sendero estrecho sube hacia las luces de la mansión.
**Tras «Beber» (`lago` bebido):**
Samantha se arrodilla en la orilla, junta las manos y bebe. El agua está helada, pero le despeja la cabeza.
**Persecución (solo esto)**
El lago, oscuro e inmóvil. No hay tiempo para detenerse.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar**
`_frag/cap4/llegada`.
**Siempre (salvo en la persecución)**
El sendero baja entre la hierba hasta un pequeño lago. El agua está tan quieta que parece un espejo, y la niebla flota sobre ella sin llegar a rozarla. Todo está en silencio. El aire huele a agua quieta y a musgo. Samantha se acerca a la orilla y, durante un momento, se permite respirar despacio. Al otro lado, un sendero estrecho sube hacia las luces de la mansión.
**Tras «Beber» (`lago` bebido):**
Samantha se arrodilla en la orilla, junta las manos y bebe. El agua está helada y sabe a tierra, pero le despeja la cabeza.
**Persecución (solo esto)**
El lago, oscuro e inmóvil. No hay tiempo para detenerse.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «El aire huele a agua quieta y a musgo» (olor; EXT-06, agua quieta).
- «y sabe a tierra», el agua al beber (gusto).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
