---
id: cap3/candado
capitulo: 3
estado: implementada
pasaje: Candado
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$combinacion]
escribe_estado: [$combinacion (el campo), $estado's inventario (Llave, en el enlace del acierto)]
salidas: [cap3/vitrina-abierta, cap3/candado-fallido, cap3/recepcion]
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
- El campo de texto y el enlace «Probar la combinación» están aquí mismo. Un campo vacío cuenta como combinación no válida y va a `Candado Fallido` (decidido por el autor, T-060).
- Además hay un enlace para volver sin probar: «Soltar el candado», a `Recepción` (decidido por el autor, T-060; transición nueva, pendiente en `diseno/cap3/diseno.md`: T-079).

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
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 109), aprobado por el autor sin la última frase. El markup del campo, de la comprobación de 0812 y de la Llave en el inventario lo fija T-093 (T-081: `$combinacion` suelta, respuesta de arquitectura). -->
Samantha se agacha frente a la vitrina y toma el candado entre los dedos. Es pequeño y pesado, de latón gastado, más frío de lo que debería. El arco de acero atraviesa las asas de las dos hojas de cristal sin dejar un milímetro de holgura.
En el cuerpo del candado hay cuatro ruedecillas numeradas, del cero al nueve. Las hace girar con la yema del pulgar, una a una, y cada clic suena demasiado fuerte en el silencio de la recepción. No hay ninguna marca, ninguna muesca que delate cuál es la buena; solo el brillo de la llave al otro lado del cristal, a unos centímetros de su mano.
Samantha contiene la respiración. Cuatro números. Diez mil combinaciones.

(input: bind $combinacion)
(link: "Probar la combinación")[
(if: $combinacion is "0812")[
(set: $estado's inventario to it + (a: "Llave"))
(go-to: "Vitrina Abierta")
]
(else:)[(go-to: "Candado Fallido")]
]
[[Soltar el candado->Recepción]]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se agacha frente a la vitrina y toma el candado entre los dedos. Es pequeño y pesado, de latón gastado, más frío de lo que debería. Huele a metal y a grasa vieja. El arco de acero atraviesa las asas de las dos hojas de cristal sin dejar un milímetro de holgura.
En el cuerpo del candado hay cuatro ruedecillas numeradas, del cero al nueve. Las hace girar con la yema del pulgar, una a una, ásperas bajo la piel, y cada clic suena demasiado fuerte en el silencio de la recepción. No hay ninguna marca, ninguna muesca que delate cuál es la buena; solo el brillo de la llave al otro lado del cristal, a unos centímetros de su mano.
Samantha contiene la respiración. Cuatro números. Diez mil combinaciones.

(input: bind $combinacion)
(link: "Probar la combinación")[
(if: $combinacion is "0812")[
(set: $estado's inventario to it + (a: "Llave"))
(go-to: "Vitrina Abierta")
]
(else:)[(go-to: "Candado Fallido")]
]
[[Soltar el candado->Recepción]]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Huele a metal y a grasa vieja» (olor del candado).
- «ásperas bajo la piel» (tacto de las ruedecillas).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
