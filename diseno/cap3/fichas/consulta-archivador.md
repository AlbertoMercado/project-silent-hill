---
id: cap3/consulta/archivador
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's verdad (lector)]
escribe_estado: [$lectura (lector, en el enlace)]
salidas: [_frag/verdad/enlace_abrir, cap3/expediente, cap3/consulta]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Consulta Archivador». Decisiones: V-1, V-5, D-44 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
En el archivador, Samantha encuentra un expediente con su nombre.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha recorre con los dedos diferentes expedientes hasta que se paraliza al encontrar uno con su nombre (esquema).
- Un enlace abre la lectura con el lector común (`_frag/verdad/enlace_abrir`, D-44); en el cap. 3 es siempre el fragmento 1 (V-1).
- Puede no leerlo y volver a la sala.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Archivador» del `.twee`, sin nada que adelante el contenido.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11): tampoco aquí, antes de abrirlo

## Tono
Parálisis, miedo a saber.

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

