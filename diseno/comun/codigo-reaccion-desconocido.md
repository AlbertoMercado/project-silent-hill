---
id: comun/codigo-reaccion-desconocido
capitulo: comun
estado: implementada
pasaje: _frag/codigo/reaccion/desconocido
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
Esqueleto de diseno-capitulos (T-054, 2026-12-02). Pasaje: «_frag/codigo/reaccion/desconocido», en shared/comun/codigo_reacciones.twee (lo escribe implementacion, T-055).
De docs/CODIGO-ENCADENADO.md §2, §5, §5 bis y §6 y de shared/juego/codigo_reaccion.twee: dónde vive y cómo se llama; que la elige `Comprobación del código` cuando `$codigo's resultado` es `valido` y `$codigo's sin_estado` es cierto (el código empieza por UNKNOWN: código antiguo válido sin estado); que debajo van el añadido del capítulo (`_frag/capN/codigo/desconocido`, si existe) y «Comenzar capítulo N», como con un código válido; que el código aún no se ha aplicado.
De diseno/cap3/diseno.md: D-02, D-32 (tabla), D-33 y D-46. Canon: CHE-06, CHE-08, CHE-11, M-04, M-06, M-07, M-11, EST-01; C5 y N1 (bible/control-calidad.md); bible/estilo.md (formato del diálogo, anglicismos, moraleja).
Texto base: «Código Desconocido» del deployment del cap. 3, sin «Después… vuelve a verme» (D-32).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor; T-075). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire no consigue leer el camino del lector en el código, se desconcierta y, aun así, lo deja pasar con una sonrisa inquietante.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se ve con UNKNOWN: un código antiguo, válido pero sin estado (`valido` con `sin_estado` cierto; D-02, docs/CODIGO-ENCADENADO.md §6). Ningún código nuevo lo genera. La elige `Comprobación del código`, no la reacción.
- Desconcierto: no consigue entender, o leer, el camino del lector (D-32).
- **La deja pasar** (D-02, D-32): se quita «Después… vuelve a verme», que impedía continuar. Nada en el texto dice que haya que volver con otro código: el consejo de repasar lo hecho no impide seguir (DUDA-5 a).
- Se desvanece en la oscuridad y, justo antes, sonríe; la sonrisa queda suspendida y se desvanece también (base del `.twee`; CHE-08). La escena termina ahí: justo debajo, `Comprobación del código` pone «Comenzar capítulo N».
- Habla al lector, no a Samantha (CHE-08). Diálogo con el formato de estilo.md: `(text-colour:purple)[Cheshire: ] —…`. Narración en presente (EST-01).
- Una sola versión, sin variantes: no cambia aunque antes hubiera fallos (decidido por el autor, T-054, DUDA-6 a). No tiene enlaces ni cambia estado.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base, «Código Desconocido» del `.twee`: sus ojos recorren el código una y otra vez, en silencio; no sonríe; los labios se tensan y una ceja se arquea; «—Es extraño. No consigo entenderlo…», levanta la mirada; la voz más baja y seria, sin su musicalidad traviesa; un silencio espeso; la oscuridad sube por sus piernas como un velo líquido, no se resiste; justo antes de desaparecer, la sonrisa, lenta, inquietante, que queda suspendida en la penumbra.
- Erratas de la base: `[Cheshire: ]—` → `[Cheshire: ] —` (estilo.md); «entenderlo... —levanta la mirada— Tal vez» → «entenderlo… —levanta la mirada—. Tal vez» (puntos suspensivos de un carácter, como el resto, y punto tras la acotación).
- Se quita de la base «Cheshire sostiene el papel frente a su rostro» (decidido por el autor, T-054, DUDA-4 a) y «llena la habitación» → la oscuridad, sin lugar (la habitación es de Recapitulación).
- Se queda «Tal vez deberías dar un repaso a lo que has hecho hasta ahora…»: es un consejo y no impide seguir (decidido por el autor, T-054, DUDA-5 a).
- Se quita «Por primera vez» de «Por primera vez, no sonríe»: es falso si el lector ya vio la reacción a un código erróneo, o desde el cap. 4 (decidido por el autor, T-054, DUDA-7 a).

## Prohibido
- Que no deje pasar, o que pida volver con otro código (D-32).
- Explicar por qué no puede leerlo (código antiguo, falta de datos): se queda en desconcierto (M-07).
- Adelantar o insinuar la Verdad o quién es Cheshire (C5: CHE-09, CHE-10, CHE-12…CHE-15; M-11).
- Explicar dónde ocurre el juego o qué es Cheshire, o usar etiquetas clínicas (M-06, M-07).
- Tecnicismos en boca de Cheshire: «eslabón», «posición», «tabla», «validar», «resultado», «estado» (D-32).
- Nada propio de un capítulo: ni el número de capítulo, ni lugares (la «habitación» de Recapitulación), ni objetos (el papel), ni personajes. Lo propio de un capítulo va en su añadido `_frag/capN/codigo/desconocido` (§5 bis); el cap. 3 no tiene (D-46).
- Leer `$estado` o variar con la afinidad (CHE-11): el código aún no se ha aplicado (`_frag/codigo/aplicar` va dentro del enlace de salida), así que `$estado` no es todavía el de este capítulo.
- Enlaces, `(goto:)`, `(set:)` o cualquier cambio de estado: la salida la pone `Comprobación del código` (regla 4, §5 bis).
- Anglicismos y moraleja final (bible/estilo.md).

## Tono
Desconcierto serio, sin su musicalidad; inquietud al final (la sonrisa suspendida).

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna (DUDA-6 a).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->
Los ojos de Cheshire recorren el código una y otra vez, en silencio. No sonríe. Sus labios se tensan y una ceja se arquea con evidente desconcierto.

(text-colour:purple)[Cheshire: ] —Es extraño. No consigo entenderlo… —levanta la mirada—. Tal vez deberías dar un repaso a lo que has hecho hasta ahora… —su voz suena más baja, más seria, carente de la habitual musicalidad traviesa.

Un silencio espeso lo llena todo.
La oscuridad comienza a extenderse a su alrededor, subiendo por sus piernas, envolviéndola como un velo líquido. Cheshire no se resiste: deja que la sombra la consuma poco a poco, como si se fundiera con ella.
Y justo antes de desaparecer por completo… sus labios se curvan.
Una sonrisa.
Lenta. Inquietante.
Lo último que queda en la penumbra es esa sonrisa suspendida en el aire… hasta desvanecerse también.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Los ojos de Cheshire recorren el código una y otra vez, en silencio. No sonríe. Sus labios se tensan y una ceja se arquea con evidente desconcierto.

(text-colour:purple)[Cheshire: ] —Es extraño. No consigo entenderlo… —levanta la mirada—. Tal vez deberías dar un repaso a lo que has hecho hasta ahora… —su voz suena más baja, más seria, carente de la habitual musicalidad traviesa.

Un silencio espeso lo llena todo, tan denso que casi se puede tocar.
La oscuridad comienza a extenderse a su alrededor, subiendo por sus piernas, envolviéndola como un velo líquido y frío. Cheshire no se resiste: deja que la sombra la consuma poco a poco, como si se fundiera con ella.
Y justo antes de desaparecer por completo… sus labios se curvan.
Una sonrisa.
Lenta. Inquietante.
Lo último que queda en la penumbra es esa sonrisa suspendida en el aire… hasta desvanecerse también.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «tan denso que casi se puede tocar» (tacto; el silencio espeso, ya en la narración).
- «y frío» (temperatura; el velo líquido de la oscuridad, ya en la narración).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna: DUDA-4 (papel), DUDA-5 (consejo de repasar), DUDA-6 (sin variantes) y DUDA-7 («por primera vez») las decidió el autor en T-054 y están en «Hechos obligatorios» y «Detalles permitidos».
