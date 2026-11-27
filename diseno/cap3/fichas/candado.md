---
id: cap3/candado
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: []
escribe_estado: [$estado's inventario (Llave, en el enlace del acierto)]
salidas: [cap3/vitrina-abierta, cap3/candado-fallido]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Candado». Decisiones: D-38; M-13 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha inspecciona el candado de la vitrina, que pide cuatro números, y el lector prueba una combinación.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- El candado pide 4 números (HOS-09).
- Hay un campo de texto para que el lector escriba la combinación y un enlace para probarla (esquema).
- Con 0812 se abre (M-13): «Llave» entra en el inventario dentro del enlace y va a `Vitrina Abierta`. Con cualquier otra, `Candado Fallido` (D-38).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Dar la combinación o una pista: está en el acertijo (M-13).
- Explicar el significado de 0812: no tiene ninguno en la historia (M-13).

## Tono
Concentración.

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

