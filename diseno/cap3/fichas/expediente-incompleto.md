---
id: cap3/expediente/incompleto
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: [$lectura (lector, en el enlace)]
salidas: [_frag/verdad/enlace_abrir, cap3/expediente, cap3/consulta]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Expediente Incompleto». Decisiones: V-2, V-5, D-44 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha cierra el expediente sin terminarlo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha cierra el expediente antes de llegar al final (V-2).
- No cambia nada: ni Verdad, ni consulta, ni Marta, ni afinidad (V-3).
- Puede volver a abrirlo, desde la página 1 (`_frag/verdad/enlace_abrir`), o dejarlo y volver a la sala (D-44).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Expediente Incompleto» del `.twee`.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11): no resume las páginas no leídas

## Tono
Huida de lo que no quiere leer.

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

