---
id: cap3/consulta
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/consulta/escritorio, cap3/consulta/archivador, cap3/hall]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Sala de Consulta». Decisiones: D-17 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha entra en la sala de consultas vacía, igual que cuando estuvo en el capítulo anterior.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha recorre la sala con la mirada: parece igual que cuando estuvo en el cap. 2 (esquema; HAR-02).
- Opciones: revisar el escritorio, revisar el archivador y volver al hall.
- Se cierra tras leer el expediente completo (D-17).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Sala de Consulta» del `.twee`.
- HAR-02: diván de cuero negro, sillón, estanterías, gran ventanal.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11)

## Tono
Intromisión silenciosa.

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

