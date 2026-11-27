---
id: cap3/puerta-principal
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3's puerta]
escribe_estado: [$estado's cap3's puerta (guarda)]
salidas: [cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Puerta Principal». Decisiones: D-28, D-37 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha intenta salir por la puerta principal y la encuentra cerrada.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La puerta principal está cerrada; Samantha se frustra y maldice (esquema).
- La primera vez ve un destello al otro lado de la recepción, que está vacía: solo el destello detrás del mostrador (HOS-09, D-28). Eso desbloquea «Asomarse a la recepción».
- La primera visita se marca con guarda (D-34).
- Vuelve al hall (D-06).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Puerta Principal» del `.twee`.

## Prohibido
- «Las enfermeras en recepción hojeaban papeles» del `.twee`: la recepción está vacía (D-28).
- Decir que el destello es una llave: lo descubre en la recepción.

## Tono
Frustración.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Segunda visita y siguientes (sin la llave): la sigue encontrando cerrada; suspira y tira del picaporte, inútil (esquema).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

