---
id: cap4/papeles
capitulo: 4
estado: implementada
pasaje: Papeles
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [$estado's verdad, c4 (papeles, cheshire, fase)]
escribe_estado: [$lectura (lector, en el enlace)]
salidas: [Mirador, Papeles Lectura, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Papeles». Decisiones: D4-17, D4-18 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Ladera abajo, papeles tirados entre los arbustos; entre ellos, un documento de la Verdad.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- Papeles tirados, húmedos, entre los arbustos.
- Con `$estado's verdad` 0: un expediente tirado entre los demás; enlace «Abrir el expediente» (`_frag/verdad/enlace_abrir`, destino `Papeles Lectura`).
- Con `$estado's verdad` 1: una especie de grabadora entre los papeles; enlace «Inspeccionar la grabadora» (mismo lector).
- Con `papeles` leidos: ya no hay nada que leer (D4-18).
- En la persecución no se lee: solo caminos.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Adelantar el contenido del fragmento.

## Tono
Curiosidad y aprensión.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Un mismo texto para todas las visitas. Verdad 0 (el expediente) o 1 (la grabadora), mientras `papeles` sea sin_leer (leer a medias deja volver, D4-18); con `papeles` leidos, ya no queda nada. Con Cheshire: se sienta a esperar con fastidio (autor). En la cuenta, lo que muestre `_frag/cap4/llegada`. **En la persecución, solo una línea de prisa**: no es momento de leer (autor, 2026-12-20; D4-27).

## Narración
<!-- Borrador de la IA sobre las indicaciones del autor (2026-12-20; regla «Huecos», T-182), aceptado por él: del autor son los papeles clínicos y de gestión esparcidos, algo que llama la atención entre ellos (el expediente con su nombre o la grabadora), Cheshire esperando con fastidio en un tronco y la prisa en la persecución. De la IA, la redacción, los ejemplos de papeles, la carpeta color crema (como las del archivador de la consulta, cap. 3, `consulta.twee`) y las luces de la mansión (D4-09). No se menciona al enfermero del mirador (T-184). La grabadora: el texto se para antes de pulsar el botón, que es de la primera página del fragmento 2 (D4-17).
Va después de `_frag/cap4/llegada`; los enlaces («Abrir el expediente», «Inspeccionar la grabadora»), los caminos y la charla no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Siempre (salvo en la persecución)**
Samantha baja con cuidado por la ladera, agarrándose a las ramas para no resbalar. Abajo, entre los arbustos, el suelo está cubierto de papeles: hojas sueltas, carpetas abiertas, formularios a medio rellenar, muchos ya empapados por la humedad de la hierba. Samantha recoge uno: un parte de medicación con el membrete del hospital. Otro es un cuadrante de turnos; otro, una lista de pedidos de material. Papeles clínicos y de gestión, desperdigados por todas partes. Arriba, por encima del mirador, apenas se adivinan las luces de la mansión.
**Con Cheshire (estado `acompana`):**
Cheshire baja detrás de ella, resoplando. Echa un vistazo a los papeles con cara de fastidio, se sienta en un tronco caído y se cruza de brazos, esperando a que Samantha termine.
**Verdad 0, sin leer:**
Entre tanto papel, algo le llama la atención: una carpeta de color crema, más gruesa que las demás. En la etiqueta, escrito a mano, lee su propio nombre.
**Verdad 1, sin leer:**
Entre tanto papel, algo le llama la atención: una pequeña grabadora, medio hundida en la hierba, con la cinta todavía dentro.
**Con `papeles` leidos:**
Entre los papeles ya no queda nada que le interese.
**Persecución (solo esto)**
No hay tiempo. Samantha pasa entre los papeles desperdigados sin mirarlos siquiera. Lo único que importa ahora es escapar.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar**
`_frag/cap4/llegada`.
**Siempre (salvo en la persecución)**
Samantha baja con cuidado por la ladera, agarrándose a las ramas para no resbalar. Las hojas, mojadas, le dejan las palmas frías. Abajo, entre los arbustos, el suelo está cubierto de papeles: hojas sueltas, carpetas abiertas, formularios a medio rellenar, muchos ya empapados por la humedad de la hierba. Samantha recoge uno: un parte de medicación con el membrete del hospital. Otro es un cuadrante de turnos; otro, una lista de pedidos de material. Papeles clínicos y de gestión, desperdigados por todas partes. Huelen a tinta corrida y a tierra. Arriba, por encima del mirador, apenas se adivinan las luces de la mansión.
**Con Cheshire (estado `acompana`):**
Cheshire baja detrás de ella, resoplando. Echa un vistazo a los papeles con cara de fastidio, se sienta en un tronco caído y se cruza de brazos, esperando a que Samantha termine.
**Verdad 0, sin leer:**
Entre tanto papel, algo le llama la atención: una carpeta de color crema, más gruesa que las demás. En la etiqueta, escrito a mano, lee su propio nombre.
**Verdad 1, sin leer:**
Entre tanto papel, algo le llama la atención: una pequeña grabadora, medio hundida en la hierba, con la cinta todavía dentro.
**Con `papeles` leidos:**
Entre los papeles ya no queda nada que le interese.
**Persecución (solo esto)**
No hay tiempo. Samantha pasa entre los papeles desperdigados sin mirarlos siquiera. Lo único que importa ahora es escapar.
**Al final**
`_frag/cap4/caminos` y `_frag/cap4/charla`.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «Las hojas, mojadas, le dejan las palmas frías» (tacto, temperatura).
- «Huelen a tinta corrida y a tierra», los papeles (olor; papeles húmedos, hecho de la ficha).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
