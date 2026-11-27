---
id: cap3/vitrina-abierta
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/recepcion-marta]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Vitrina Abierta». Decisiones: D-12, D-38 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La vitrina se abre y Samantha coge la llave de la puerta principal.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La vitrina se abre y Samantha coge la llave (esquema).
- La etiqueta que cuelga de la llave dice «Puerta Principal» (HOS-09).
- Abrir la vitrina hace ruido: el cristal, el candado (D-28). Prepara que Marta vuelva.
- Su único enlace es salir de la recepción, que lleva a `Recepción Marta` (D-12, D-38).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Que aparezca Marta aquí: aparece al salir.

## Tono
Triunfo breve que se tuerce con el ruido.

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

