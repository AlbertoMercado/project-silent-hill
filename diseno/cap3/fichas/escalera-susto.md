---
id: cap3/escalera/susto
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's encuentro]
escribe_estado: []
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/escalera/susto». Decisiones: D-09, D-42, D-33 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha empieza a subir, percibe algo en la oscuridad y Cheshire salta y la asusta.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha pone un pie en el primer peldaño (esquema).
- Percibe algo que se mueve en la oscuridad de los pisos superiores, lo que la inquieta más (esquema).
- Ve un destello azul y algo salta hacia ella: es Cheshire; Samantha cae de espaldas (esquema).
- Cheshire se siente culpable, se acerca y le pide perdón (esquema).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Susto Escaleras» y «Susto Escaleras Version 2» del `.twee`.
- CHE-06.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Explicar las incoherencias del lugar o de las heridas (M-07)

## Tono
Miedo súbito y luego culpa juguetona.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `encuentro` del cap. 2 es si: al pisar el peldaño tiene un pequeño recuerdo de la mujer de la planta 3 y un escalofrío (esquema).
- Si no (también UNKNOWN, D-33): siente inquietud al ver la oscuridad de los pisos superiores (esquema).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

