---
id: cap3/consulta
capitulo: 3
estado: implementada
pasaje: Sala de Consulta
aprobacion: 2026-12-13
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
<!-- Texto del autor (T-060): base, «Sala de Consulta» del .twee, en presente; «minutos antes» → «la última vez»; añadidos de HAR-02 (cuero negro, estanterías, ventanal) y los enlaces del archivador y del hall. Aprobado por el autor (2026-12-03). Mismo texto en todas las visitas (la ficha no tiene variantes).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha empuja la puerta con cautela. El chirrido de la bisagra le suena más fuerte de lo que esperaba, como si todo el hospital la oyera entrar.
La sala de consultas está exactamente igual que la última vez:
El sillón donde se sentaba el doctor Hartmann, todavía con la hendidura marcada en el respaldo.
El diván de cuero negro donde ella permaneció inmóvil, ahora vacío, como si aún guardara el calor de su cuerpo.
Las estanterías, cargadas de libros y carpetas. El gran ventanal, que deja entrar una luz quieta, sin sombras.
El escritorio domina la estancia, abarrotado de papeles apilados sin demasiado orden: carpetas abiertas, notas rápidas en hojas arrugadas y un bolígrafo que parece abandonado a toda prisa.
Junto a la mesa hay un archivador metálico. Uno de sus cajones está abierto lo justo para dejar ver el borde de unas carpetas de color crema, con etiquetas apenas legibles desde la distancia.
Samantha se acerca despacio. Aquí el aire parece más pesado, cargado de una calma que roza lo inquietante.
Con la punta de los dedos, recorre el respaldo del diván. Luego su mirada vuelve al cajón entreabierto.
La curiosidad la quema.
Traga saliva.

**Enlaces**
- «Revisar el escritorio»: va a `Consulta Escritorio`.
- «Revisar el archivador»: va a `Consulta Archivador`.
- «Volver al hall»: va a `Hall` (sale físicamente de la sala).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha empuja la puerta con cautela. El chirrido de la bisagra le suena más fuerte de lo que esperaba, como si todo el hospital la oyera entrar.
La sala de consultas está exactamente igual que la última vez:
El sillón donde se sentaba el doctor Hartmann, todavía con la hendidura marcada en el respaldo.
El diván de cuero negro donde ella permaneció inmóvil, ahora vacío, como si aún guardara el calor de su cuerpo.
Las estanterías, cargadas de libros y carpetas. El gran ventanal, que deja entrar una luz quieta, sin sombras.
El escritorio domina la estancia, abarrotado de papeles apilados sin demasiado orden: carpetas abiertas, notas rápidas en hojas arrugadas y un bolígrafo que parece abandonado a toda prisa.
Junto a la mesa hay un archivador metálico. Uno de sus cajones está abierto lo justo para dejar ver el borde de unas carpetas de color crema, con etiquetas apenas legibles desde la distancia.
Samantha se acerca despacio. Huele a cuero y a papel. Aquí el aire parece más pesado, cargado de una calma que roza lo inquietante.
Con la punta de los dedos, recorre el respaldo del diván. El cuero cruje levemente bajo su roce. Luego su mirada vuelve al cajón entreabierto.
La curiosidad la quema.
Traga saliva.

**Enlaces**
- «Revisar el escritorio»: va a `Consulta Escritorio`.
- «Revisar el archivador»: va a `Consulta Archivador`.
- «Volver al hall»: va a `Hall` (sale físicamente de la sala).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Huele a cuero y a papel» (olor; el cuero del diván de HAR-02).
- «El cuero cruje levemente bajo su roce» (sonido y tacto del diván).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
