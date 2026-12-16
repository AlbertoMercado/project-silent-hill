---
id: cap3/escalera
capitulo: 3
estado: implementada
pasaje: Escalera
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: [$estado's cap3 (escalera, cheshire_hall, acertijo), $estado's inventario (Llave)]
escribe_estado: [$estado's cap3's escalera, cordura −1 si susto (guarda); en el enlace: $estado's cap3's acertijo, afinidad +5]
salidas: [cap3/escalera/plan, cap3/escalera/susto, _frag/cordura/cambiar, cap3/escalera/patio, cap3/cheshire/acertijo, _frag/afinidad/cambiar, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Escalera». Decisiones: D-07, D-08, D-09, D-10, D-36, D-41, D-42 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha va a la escalera; Cheshire la espera o la asusta, y acaba revelándole la puerta del patio.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Muestra `_frag/cap3/escalera/plan` si Cheshire esperaba, o `_frag/cap3/escalera/susto` si no (D-42).
- Termina siempre con `_frag/cap3/escalera/patio` (D-09).
- Con guarda de primera vez: `escalera` visitada y, con el susto, cordura −1 (esquema, D-36).
- Si lleva el acertijo, no ha preguntado aún y todavía no tiene la llave (no ha abierto la vitrina; T-153), un enlace para preguntar a Cheshire por él: muestra `_frag/cap3/cheshire/acertijo` y suma afinidad +5 (D-10, D-41).
- Vuelve al hall.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
El de cada fragmento.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Escena contenedora (T-060): sin texto propio; el texto está en los fragmentos `plan`, `susto` y `patio`, con ficha propia. Orden y enlaces aprobados por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe. -->
**Orden**
1. Si Cheshire esperaba (`cheshire_hall` es esperando): `_frag/cap3/escalera/plan`. Si no: `_frag/cap3/escalera/susto`; dentro del susto, si ya se vieron en la 207, una línea de Cheshire que lo recuerda (DUDA resuelta, opción b; el texto va en la ficha `escalera-susto` y la clave que lo recuerda es `cheshire_207`, D-34, D-42).
2. Siempre: `_frag/cap3/escalera/patio` (Cheshire revela la puerta del patio).
3. Los enlaces.

**Enlaces**
- «Preguntarle por el acertijo»: solo si lleva el acertijo, no ha preguntado aún (`acertijo` es encontrado) y no tiene la `Llave` en el inventario (D-10). Muestra en la misma escena `_frag/cap3/cheshire/acertijo` y suma afinidad +5 (D-10, D-41); después desaparece.
- «Alejarse de la escalera»: vuelve a `Hall`. No dice «Volver al hall» porque Samantha no sale de ninguna sala: ya está en el hall.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Orden**
1. Si Cheshire esperaba (`cheshire_hall` es esperando): `_frag/cap3/escalera/plan`. Si no: `_frag/cap3/escalera/susto`; dentro del susto, si ya se vieron en la 207, una línea de Cheshire que lo recuerda (DUDA resuelta, opción b; el texto va en la ficha `escalera-susto` y la clave que lo recuerda es `cheshire_207`, D-34, D-42).
2. Siempre: `_frag/cap3/escalera/patio` (Cheshire revela la puerta del patio).
3. Los enlaces.

**Enlaces**
- «Preguntarle por el acertijo»: solo si lleva el acertijo, no ha preguntado aún (`acertijo` es encontrado) y no tiene la `Llave` en el inventario (D-10). Muestra en la misma escena `_frag/cap3/cheshire/acertijo` y suma afinidad +5 (D-10, D-41); después desaparece.
- «Alejarse de la escalera»: vuelve a `Hall`. No dice «Volver al hall» porque Samantha no sale de ninguna sala: ya está en el hall.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- RESUELTA (autor, 2026-12-03: opción b; clave `cheshire_207`, T-085, D-42). DUDA (texto): si el susto, cuando Samantha ya ha hablado con Cheshire en la 207, debe darse por enterado. Opciones: (a) igual, sin referencia (D-09); (b) una línea de Cheshire que lo recuerde.
