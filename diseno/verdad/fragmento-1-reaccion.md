---
id: verdad/1/reaccion
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/1/reaccion
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha]
lugares: []
lee_estado: [_brazos (temporal de quien muestra `_frag/verdad/reaccion`)]
escribe_estado: []
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-049, 2026-12-02). Pasaje: «_frag/verdad/1/reaccion», en shared/verdad/fragmento-1.twee (lo escribe implementacion, T-029).
De docs/VERDAD.md: dónde vive el texto, el nombre del pasaje y que el lector común (shared/logic/verdad.twee) pagina, decide «completo» y suma la Verdad: el lector muestra la reacción solo tras una lectura completa; la reacción no escribe estado.
De diseno/cap3/diseno.md: D-15, D-18 y V-1…V-5. Canon: M-11, SAM-07, SAM-13, SAM-14, SAM-15, HAR-07, MAR-06; N8 (bible/control-calidad.md).
Lo que es del cap. 3 (Consulta Archivador, Expediente, Expediente Completo e Incompleto, Marta, cierre de la consulta) está en diseno/cap3/fichas/.
Siguiente paso: preparacion-pasaje («Narración»). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Tras leer completo el fragmento 1, Samantha busca en sus brazos la prueba del corte de los 8 años y encuentra cicatrices, o la piel limpia y la duda.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Solo se ve tras leer el fragmento 1 completo; lo garantiza `_frag/verdad/reaccion` (docs/VERDAD.md §2).
- Samantha, temblando, baja la mirada a sus brazos, gira las muñecas y recorre la piel con los ojos buscando una prueba que confirme las páginas (V-4). Base: la frase «Temblando, baja la mirada hacia sus brazos…» de «Expediente Completo» del `.twee`, que sale del capítulo y pasa aquí.
- Lo que ve depende de `_brazos` (ver «Variantes»). La reacción **no lee claves de ningún capítulo**: quien la muestra define antes la temporal `_brazos` con `"marcados"` o `"limpios"` (decidido por el autor, T-049, DUDA-1 a; contrato: T-069). En el cap. 3 la define «Expediente Completo» según D-15.
- Una sola marca fresca, también si se cumplen las dos condiciones de D-15 a la vez (decidido por el autor, T-049, DUDA-2 a: como en el `.twee` y en D-15, «cicatriz reciente»).
- No cambia ningún estado y no tiene enlaces: lo que sigue (Marta, en el cap. 3) es del capítulo.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Cicatriz» y «Sin Cicatriz» del `.twee` de `Capitulo 3/deployment/`. Erratas de «Cicatriz»: «esta marcada» → «está marcada», «aún esta sensible» → «aún está sensible».

## Prohibido
- Explicar por qué tiene o no las marcas, o relacionar la marca fresca con la herida a Marta o a la mujer de la planta 3 (M-07, M-15).
- El método o el regodeo al describir las cicatrices (N8, SAM-14: con sobriedad).
- Etiquetas clínicas (M-07).
- Nada propio del cap. 3 (Marta, la consulta, las hojas en el suelo) ni que presuponga un lugar: la reacción va con el fragmento 1 en cualquier capítulo (V-4, T-038).
- Adelantar otros fragmentos.

## Tono
Sobrio. Extrañeza ante el propio cuerpo: con marcas, reconocimiento sin recuerdo; sin ellas, vacío y duda.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `_brazos` es `"marcados"`: cicatrices antiguas, delgadas y pálidas, que se cruzan «como hilos desvaídos», unas apenas sombras y otras más visibles, un mapa que no recuerda haber trazado (SAM-14); y una marca más fresca en el antebrazo derecho: un corte rojizo, no profundo, aún sensible, que arde levemente al rozarlo (D-15, SAM-13). En el cap. 3: cuchillo del cap. 2 `utilizado` o `entregado` (`$estado's heredado's cap2's cuchillo`), o `$estado's cap3's cuchillo` `usado` o `perdido` (hirió a Marta); `desconocido` cuenta como «no».
- `_brazos` es `"limpios"`: la piel está limpia, sin cortes antiguos, cicatrices ni señales frescas; se queda mirándola largo rato, como si la ausencia fuera una anomalía; la contradicción con el expediente le hiela el pecho: «¿Estaba el doctor mintiendo?» y «¿O eran sus propios recuerdos los que estaban fallando?» (SAM-14).

## Narración
<!-- Texto del autor (T-068): la frase «Temblando, baja la mirada…» de «Expediente Completo» del `.twee` (sin el espacio final), y después «Cicatriz» (caso 1, erratas «esta marcada» → «está marcada» y «aún esta sensible» → «aún está sensible») o «Sin Cicatriz» (caso 2, con las dos frases de la DUDA reescritas por el autor: sin «bajo la luz fría de la sala» y con «un corte» sin etiqueta). Aprobado por el autor (2026-12-10).
Texto plano: la implementación lo traduce a Harlowe. -->
**Texto común (los dos casos)**

Temblando, baja la mirada hacia sus brazos. Gira las muñecas, recorre la piel con los ojos como si buscara una prueba, una marca que confirmara las páginas del expediente.

**Caso 1. Con marcas (`_brazos` es `"marcados"`)**

La piel está marcada. Cicatrices antiguas, delgadas y pálidas, se cruzan como hilos desvaídos que parecen no tener principio ni fin. Algunas marcas son apenas sombras, otras más visibles, pero todas juntas dibujan un mapa que ella no recuerda haber trazado nunca.
Entonces ve una marca más fresca.
En su antebrazo derecho se distingue un corte rojizo. No es profundo, pero aún está sensible, enrojecido como una herida reciente. Al rozarla con los dedos, un leve ardor le recorre la piel.

**Caso 2. Sin marcas (`_brazos` es `"limpios"`)**

Pero su piel está limpia.
Los antebrazos, pálidos, no muestran ninguna marca. Ni cortes antiguos, ni cicatrices, ni señales frescas. Solo la textura natural de la piel, suave y sin historias que contar.
Se queda observándolos largo rato, como si la ausencia de heridas fuera en sí misma una anomalía.
El expediente hablaba de un corte… pero allí no había nada.
Solo vacío.
La contradicción le hiela el pecho.
¿Estaba el doctor mintiendo?
¿O eran sus propios recuerdos los que estaban fallando?

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común (los dos casos)**

Temblando, baja la mirada hacia sus brazos. Gira las muñecas, recorre la piel con los ojos como si buscara una prueba, una marca que confirmara las páginas del expediente. Nota el pulso golpeándole en las muñecas.

**Caso 1. Con marcas (`_brazos` es `"marcados"`)**

La piel está marcada. Cicatrices antiguas, delgadas y pálidas, se cruzan como hilos desvaídos que parecen no tener principio ni fin. Algunas marcas son apenas sombras, otras más visibles, pero todas juntas dibujan un mapa que ella no recuerda haber trazado nunca.
Entonces ve una marca más fresca.
En su antebrazo derecho se distingue un corte rojizo. No es profundo, pero aún está sensible, enrojecido como una herida reciente. Al rozarla con los dedos, un leve ardor le recorre la piel.

**Caso 2. Sin marcas (`_brazos` es `"limpios"`)**

Pero su piel está limpia.
Los antebrazos, pálidos, no muestran ninguna marca. Ni cortes antiguos, ni cicatrices, ni señales frescas. Solo la textura natural de la piel, suave y sin historias que contar.
Se queda observándolos largo rato, como si la ausencia de heridas fuera en sí misma una anomalía. Pasa los dedos por encima, despacio: nada interrumpe el tacto.
El expediente hablaba de un corte… pero allí no había nada.
Solo vacío.
La contradicción le hiela el pecho.
¿Estaba el doctor mintiendo?
¿O eran sus propios recuerdos los que estaban fallando?

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Texto común: «Nota el pulso golpeándole en las muñecas» (tacto; las muñecas que gira, en la misma frase anterior). No presupone lugar (V-4).
- Caso 2: «Pasa los dedos por encima, despacio: nada interrumpe el tacto» (tacto; la piel limpia). No presupone lugar (V-4).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- RESUELTA (autor, 2026-12-10, T-068: a y a; «Los antebrazos, pálidos, no muestran ninguna marca.» y «El expediente hablaba de un corte… pero allí no había nada.»). DUDA (para preparacion-pasaje con el autor; decidido por el autor, T-049, DUDA-4 b: lo reescribe el autor al preparar): «Sin Cicatriz» dice «El expediente hablaba de cortes, de autolesiones…», pero el fragmento 1 cuenta un solo corte, y «autolesiones» es una etiqueta clínica (M-07). Además, «bajo la luz fría de la sala» presupone un lugar, y la reacción no puede presuponerlo. Opciones para el autor: (a) reescribir la frase con un solo corte y sin etiqueta; (b) quitarla; (c) otra redacción suya.
