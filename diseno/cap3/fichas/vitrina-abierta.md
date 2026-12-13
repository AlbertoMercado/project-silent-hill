---
id: cap3/vitrina-abierta
capitulo: 3
estado: implementada
pasaje: Vitrina Abierta
aprobacion: 2026-12-13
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
- Su único enlace es salir de la recepción, que lleva a `Recepción Marta` (D-12, D-38). Texto: «Salir de la recepción», el mismo que en `Recepción` (decidido por el autor, T-060).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Que aparezca Marta aquí: aparece al salir.

## Tono
Triunfo breve que se tuerce con el ruido.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 109), aprobado tal cual por el autor. -->
Clic. Clic. Clic. La última ruedecilla encaja en su sitio con un chasquido distinto, más hondo, y el arco del candado salta hacia arriba.
Samantha se queda mirándolo un segundo, sin creérselo. Luego lo saca de las asas con dedos torpes. Al tirar de la primera hoja, la vitrina protesta: las bisagras chirrían y el vidrio vibra contra el marco con un tintineo agudo que rebota por toda la recepción. El candado se le escurre de la mano y golpea el suelo. El estruendo metálico parece no acabar nunca.
Se queda quieta, encogida, conteniendo el aliento. Escucha. Solo el zumbido del fluorescente… y, muy lejos, algo que podría ser un paso. O no.
Mete la mano en la vitrina y descuelga la llave del gancho. Pesa más de lo que esperaba, y el metal, frío, se le pega a la palma sudada. De la anilla cuelga una pequeña etiqueta de cartón amarillento, escrita a mano con letra apretada:

//«Puerta Principal»//

Samantha cierra el puño en torno a la llave y se la lleva al pecho.
Tiene que salir de aquí. Ya.

[[Salir de la recepción->Recepción Marta]]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Clic. Clic. Clic. La última ruedecilla encaja en su sitio con un chasquido distinto, más hondo, y el arco del candado salta hacia arriba.
Samantha se queda mirándolo un segundo, sin creérselo. Luego lo saca de las asas con dedos torpes. El latón está tibio de tanto manosearlo. Al tirar de la primera hoja, la vitrina protesta: las bisagras chirrían y el vidrio vibra contra el marco con un tintineo agudo que rebota por toda la recepción. El candado se le escurre de la mano y golpea el suelo. El estruendo metálico parece no acabar nunca.
Se queda quieta, encogida, conteniendo el aliento. Escucha. Solo el zumbido del fluorescente… y, muy lejos, algo que podría ser un paso. O no.
Mete la mano en la vitrina y descuelga la llave del gancho. Pesa más de lo que esperaba, y el metal, frío, se le pega a la palma sudada. De la anilla cuelga una pequeña etiqueta de cartón amarillento, áspera al tacto, escrita a mano con letra apretada:

//«Puerta Principal»//

Samantha cierra el puño en torno a la llave y se la lleva al pecho.
Tiene que salir de aquí. Ya.

[[Salir de la recepción->Recepción Marta]]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El latón está tibio de tanto manosearlo» (temperatura; el candado estaba «más frío de lo que debería» en `candado`).
- «áspera al tacto» (textura de la etiqueta; no cambia lo que dice).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
