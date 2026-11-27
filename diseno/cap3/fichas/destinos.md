---
id: cap3/destinos
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: datos
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: [tabla de destinos del hall (texto y pasaje)]
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_datos/cap3/destinos». Decisiones: D-06, D-35 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Tabla de datos con el texto del enlace y el pasaje de cada destino del menú del hall.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Una fila por destino: puerta principal (a `Puerta Principal` o, con la llave, a `Salida Puerta`), recepción, aseos, cafetería, biblioteca, escalera, sala de consultas y patio (tabla «Transiciones»).
- Solo datos: la disponibilidad la decide el menú (D-35, regla 6).
- El destino de la escalera tiene dos textos: el normal y acercarse a Cheshire, cuando espera (D-07).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Los textos de enlace del `.twee` como base («Asomarse a la Recepción», «Salir al patio»…).

## Prohibido
- Enlaces escritos como strings: la tabla guarda texto y pasaje por separado (regla 6).

## Tono
Textos de enlace breves, en la voz de las decisiones de Samantha.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- DUDA (texto): si el destino de la puerta principal con la llave cambia de texto o no (D-37). Opciones: (a) el mismo texto siempre; (b) un texto que diga que usa la llave.
