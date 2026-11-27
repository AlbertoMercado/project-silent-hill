---
id: cap3/hall
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: hub
personajes: [samantha, hartmann]
lugares: [hospital]
lee_estado: [$estado's cap3's consulta]
escribe_estado: [$estado's cap3's consulta (hartmann_sale a abierta, guarda)]
salidas: [cap3/hall/hartmann, cap3/hall/menu]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Hall». Decisiones: D-06, S-3 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Vuelta al hall desde cualquier sala: Samantha vuelve al centro de la planta 1 y elige otro destino.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es el hub único del capítulo: todas las salas vuelven aquí (D-06).
- La primera vez que `consulta` es hartmann_sale (vuelve de aseos, cafetería o biblioteca), muestra `_frag/cap3/hall/hartmann` y pasa a abierta, con guarda (S-3).
- Al final, el menú del hall.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Salir» del `.twee` (la vuelta al hall), en versión breve.
- HOS-05.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Repetir la escena de Marta de Inicio.

## Tono
Breve; el hall como lugar de paso cada vez más familiar e inquietante.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Texto corto de vuelta; con hartmann_sale, primero la escena de Hartmann.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- DUDA (texto): si la vuelta cambia con la cordura (M-05 lo permite, no lo exige). Opciones: (a) un solo texto; (b) una línea distinta en Pánico.
