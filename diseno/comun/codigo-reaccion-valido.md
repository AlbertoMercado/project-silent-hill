---
id: comun/codigo-reaccion-valido
capitulo: comun
estado: implementada
pasaje: _frag/codigo/reaccion/valido
aprobacion: 2026-12-13
tipo: fragmento
personajes: [cheshire]
lugares: []
lee_estado: [ninguno (no varía con `$codigo's intentos`; DUDA-6 a)]
escribe_estado: [ninguno (el código lo aplica el enlace «Comenzar capítulo N», con `_frag/codigo/aplicar`)]
salidas: [ninguna (la salida «Comenzar capítulo N» la pone `Comprobación del código`, debajo de la reacción)]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-054, 2026-12-02). Pasaje: «_frag/codigo/reaccion/valido», en shared/comun/codigo_reacciones.twee (lo escribe implementacion, T-055).
De docs/CODIGO-ENCADENADO.md §2, §5 y §5 bis y de shared/juego/codigo_reaccion.twee: dónde vive y cómo se llama; que la elige `Comprobación del código` cuando `$codigo's resultado` es `valido` y `$codigo's sin_estado` es falso (con UNKNOWN se elige `desconocido`); que debajo van el añadido del capítulo (`_frag/capN/codigo/valido`, si existe) y «Comenzar capítulo N», que aplica el código y va a la primera escena; que el código aún no se ha aplicado.
De diseno/cap3/diseno.md: D-32 (tabla) y D-46. Canon: CHE-01, CHE-06, CHE-08, CHE-11, M-04, M-06, M-07, M-11, EST-01; C5 y N1 (bible/control-calidad.md); bible/estilo.md (formato del diálogo, anglicismos, moraleja).
Texto base: «Código Válido» del deployment del cap. 3.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor; T-075). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire reconoce el camino del lector en el código, sonríe con expectación y se funde en la oscuridad para dejarlo pasar.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se ve con un código válido que no empieza por UNKNOWN (`valido` y `sin_estado` falso, docs/CODIGO-ENCADENADO.md §2; UNKNOWN tiene su propia reacción, `desconocido`). La elige `Comprobación del código`, no la reacción.
- Cheshire lee el código, reconoce en él el camino del lector hasta ahora, sonríe y deja pasar (D-32). No dice qué significa el código ni qué decisiones resume (M-04).
- Se desvanece en la oscuridad y deja la sonrisa flotando un instante (base del `.twee`; CHE-08). La escena termina ahí: justo debajo, `Comprobación del código` pone «Comenzar capítulo N».
- Habla al lector, no a Samantha (CHE-08). Diálogo con el formato de estilo.md: `(text-colour:purple)[Cheshire: ] —…`. Narración en presente (EST-01).
- Una sola versión, sin variantes: no cambia aunque antes hubiera fallos (decidido por el autor, T-054, DUDA-6 a). No tiene enlaces ni cambia estado.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base, «Código Válido» del `.twee`: ladea la cabeza como si degustara cada letra, como si el código fuera más un acertijo que una clave; la sonrisa se curva despacio; «—Ya veo… Así que este ha sido tu camino por ahora…», con sorpresa y satisfacción; los ojos centellean de expectación; «—Es… interesante. Me muero de ganas de ver qué ocurrirá ahora.»; una risita breve; la oscuridad ondula como un charco de tinta que la absorbe, de los pies al torso, y la sonrisa queda flotando antes de desvanecerse; el silencio ocupa su lugar.
- Erratas de la base: `[Cheshire: ]—` → `[Cheshire: ] —` (las dos réplicas; estilo.md); «interesante—su sonrisa» → «interesante —su sonrisa»; «un filo afilado» es redundante (lo decide el autor).
- Se quita de la base «sostiene el papel entre sus dedos» (decidido por el autor, T-054, DUDA-4 a): el papel solo existe en el cap. 2, y la reacción es común.
- Se quita «pálido» de «su rostro pálido»: no está en CHE-01 (decidido por el autor, T-054, DUDA-9 a).

## Prohibido
- Decir qué significa el código o qué decisiones resume, o enumerar sus partes (M-04).
- Adelantar o insinuar la Verdad o quién es Cheshire (C5: CHE-09, CHE-10, CHE-12…CHE-15; M-11).
- Explicar dónde ocurre el juego o qué es Cheshire, o usar etiquetas clínicas (M-06, M-07).
- Tecnicismos en boca de Cheshire: «eslabón», «posición», «tabla», «validar», «resultado» (D-32).
- Nada propio de un capítulo: ni el número de capítulo, ni lugares (la «habitación» de Recapitulación), ni objetos (el papel), ni personajes, ni lo que espera al lector en el capítulo que empieza. Lo propio de un capítulo va en su añadido `_frag/capN/codigo/valido` (§5 bis); el cap. 3 no tiene (D-46).
- Leer `$estado` o variar con la afinidad (CHE-11): el código aún no se ha aplicado (`_frag/codigo/aplicar` va dentro del enlace de salida), así que `$estado` no es todavía el de este capítulo.
- Enlaces, `(goto:)`, `(set:)` o cualquier cambio de estado: la salida la pone `Comprobación del código` (regla 4, §5 bis).
- Anglicismos y moraleja final (bible/estilo.md).

## Tono
Satisfacción traviesa y expectación; inquietante en la salida (la sonrisa que flota).

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna (DUDA-6 a).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->
Cheshire ladea la cabeza como si degustara cada letra, cada número, como si el código fuera más un acertijo que una simple clave.
Sus labios se curvan lentamente en una sonrisa que le ilumina el rostro.

(text-colour:purple)[Cheshire: ] —Ya veo… —su voz mezcla sorpresa y satisfacción—. Así que este ha sido tu camino por ahora…

Levanta la vista, y sus ojos centellean de expectación.

(text-colour:purple)[Cheshire: ] —Es… interesante —su sonrisa crece como un filo—. Me muero de ganas de ver qué ocurrirá ahora.

Una risita breve, traviesa, se escapa de su garganta.
Entonces, la oscuridad empieza a ondular a su alrededor, como si fuera un charco de tinta que la absorbe lentamente. Su figura se funde en las sombras, primero los pies, luego el torso, hasta que solo queda suspendida en el aire esa sonrisa juguetona, flotando un instante más antes de desvanecerse también.
El silencio ocupa el lugar que deja tras de sí.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Cheshire ladea la cabeza como si degustara cada letra, cada número, como si el código fuera más un acertijo que una simple clave.
Sus labios se curvan lentamente en una sonrisa que le ilumina el rostro.

(text-colour:purple)[Cheshire: ] —Ya veo… —su voz mezcla sorpresa y satisfacción—. Así que este ha sido tu camino por ahora…

Levanta la vista, y sus ojos centellean de expectación.

(text-colour:purple)[Cheshire: ] —Es… interesante —su sonrisa crece como un filo—. Me muero de ganas de ver qué ocurrirá ahora.

Una risita breve, traviesa, se escapa de su garganta y se pierde en la oscuridad.
Entonces, la oscuridad empieza a ondular a su alrededor, como si fuera un charco de tinta que la absorbe lentamente. El aire se enfría. Su figura se funde en las sombras, primero los pies, luego el torso, hasta que solo queda suspendida en el aire esa sonrisa juguetona, flotando un instante más antes de desvanecerse también.
El silencio ocupa el lugar que deja tras de sí.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «y se pierde en la oscuridad» (sonido; la risita, ya en la narración; la oscuridad de CHE-08).
- «El aire se enfría.» (temperatura; corte seco mientras la oscuridad la absorbe). No presupone lugar.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna: DUDA-4 (papel), DUDA-6 (sin variantes) y DUDA-9 (rostro) las decidió el autor en T-054 y están en «Hechos obligatorios» y «Detalles permitidos».
