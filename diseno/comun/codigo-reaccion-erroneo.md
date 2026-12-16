---
id: comun/codigo-reaccion-erroneo
capitulo: comun
estado: implementada
pasaje: _frag/codigo/reaccion/erroneo
aprobacion: 2026-12-13
tipo: fragmento
personajes: [cheshire]
lugares: []
lee_estado: [$codigo's intentos (nivel de enfado; ya cuenta este fallo)]
escribe_estado: [ninguno]
salidas: [ninguna (la salida «Introducir código de nuevo» la pone `Comprobación del código`, debajo de la reacción)]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-054, 2026-12-02). Pasaje: «_frag/codigo/reaccion/erroneo», en shared/comun/codigo_reacciones.twee (lo escribe implementacion, T-055).
De docs/CODIGO-ENCADENADO.md §2, §5 y §5 bis y de shared/juego/codigo_reaccion.twee: dónde vive y cómo se llama; que la elige `Comprobación del código` cuando `$codigo's resultado` es `erroneo`; que `$codigo's intentos` ya cuenta este fallo (el primero es 1) y acumula todos los no válidos de la partida; que debajo van el añadido del capítulo (`_frag/capN/codigo/erroneo`, si existe) y la salida; que el código aún no se ha aplicado.
De diseno/cap3/diseno.md: D-32 (tabla e «Intentos») y D-46. Canon: CHE-06, CHE-08, CHE-11, M-04, M-06, M-07, M-11, EST-01; C5 y N1 (bible/control-calidad.md); bible/estilo.md (formato del diálogo, anglicismos, moraleja).
Texto base: «Código Erróneo» del deployment del cap. 3, para el nivel 1. No hay base para los niveles 2 y 3.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor; T-075). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire no reconoce el código que le dan y se irrita; con cada fallo se enfada más, y desde el tercero dice dónde buscarlo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se ve cuando el código tiene las partes que se esperan, pero alguna no la conoce (`erroneo`, docs/CODIGO-ENCADENADO.md §2). En el cap. 3: una palabra que no es del final del cap. 2. Desde el cap. 4, también cuando el carácter de control del registro no cuadra con el resto (P-003): Cheshire no puede saber qué letra falla, así que la reacción no cambia. La elige `Comprobación del código`, no la reacción.
- Cheshire no conoce lo que le han dado: se irrita y se queda esperando otro código (D-32). No deja pasar y no desaparece.
- Tres niveles según `$codigo's intentos`, que cuenta todos los códigos no válidos de la partida, este incluido: vacío, sobrante y erróneo suman en el mismo contador (D-32):
  - **1:** irritación leve, como el `.twee`.
  - **2:** más enfado.
  - **3 o más:** sigue enfadada, pero dice dónde está el código: lo que apareció escrito al final del capítulo anterior, tal cual (D-32). Sin nombrar el soporte ni quién lo dio (ver «Prohibido»). Cada reacción da la pista a su manera, con su propio texto: no hay fragmento de pista común (decidido por el autor, T-054, DUDA-1 a).
- Cada nivel tiene texto propio de esta reacción, distinto del de las otras dos (vacío, sobrante, erróneo): nueve textos en total, sin niveles compartidos (decidido por el autor, T-054, DUDA-2 a).
- Los niveles son variantes dentro del mismo pasaje (regla 7), con un solo nivel de anidación y cada macro en su línea (regla 3):
  `(if:$codigo's intentos <= 1)[…]` · `(else-if:$codigo's intentos is 2)[…]` · `(else:)[…]`.
  Lo que sea igual en los tres niveles va fuera de los `(if:)`, una sola vez. «Narración enriquecida» lleva este markup tal cual (`tools/comprobar_pasaje.py` compara texto y markup).
- Habla al lector, no a Samantha, como en la escena que pide el código (CHE-08). Diálogo con el formato de estilo.md: `(text-colour:purple)[Cheshire: ] —…`. Narración en presente (EST-01).
- No tiene enlaces ni cambia estado. Termina con Cheshire esperando: justo debajo, `Comprobación del código` pone «Introducir código de nuevo».

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base del nivel 1, «Código Erróneo» del `.twee`: se queda mirando en silencio; la sonrisa se desvanece y deja una mueca de desconcierto; «—¿Eh? ¿Estás intentando hacerte la graciosa conmigo?»; suspira y cierra los ojos, conteniendo la frustración; la sonrisa vuelve, más torcida; «—O tal vez… es que tienes demasiado miedo para continuar.»
- Erratas de la base: `[Cheshire: ]—` → `[Cheshire: ] —` (las dos réplicas; estilo.md); sobran los dos espacios al final de varias líneas.
- Trata al lector en femenino («hacerte la graciosa»), como «no seas tímida» en Recapitulación (decidido por el autor, T-054, DUDA-8 a).
- Gestos y voz de CHE-06 (ironía, preguntas, frases abiertas, canturreo); la oscuridad que la rodea (CHE-08).

## Prohibido
- Adelantar o insinuar la Verdad o quién es Cheshire (C5: CHE-09, CHE-10, CHE-12…CHE-15; M-11).
- Explicar dónde ocurre el juego o qué es Cheshire, o usar etiquetas clínicas (M-06, M-07).
- Tecnicismos en boca de Cheshire: «eslabón», «posición», «tabla», «validar», «resultado» (D-32).
- Decir qué palabra era la buena o cuál de las partes falla. Señalarlo con `$codigo's erroneos` es cosa del añadido de cada capítulo, desde el cap. 4 (§5 bis).
- Nada propio de un capítulo: ni el número de capítulo, ni lugares (la «habitación» de Recapitulación), ni objetos (el papel), ni personajes, ni el soporte donde apareció el código ni quién lo dio (el papel de Hartmann en el cap. 2, los arañazos del epílogo del cap. 3), ni «una palabra» (desde el cap. 4 el código tiene varias). Lo propio de un capítulo va en su añadido `_frag/capN/codigo/erroneo` (§5 bis); el cap. 3 no tiene (D-46).
- Leer `$estado` o variar con la afinidad (CHE-11): el código aún no se ha aplicado (`_frag/codigo/aplicar` va dentro del enlace de salida), así que `$estado` no es todavía el de este capítulo.
- Enlaces, `(goto:)`, `(set:)` o cualquier cambio de estado: la salida la pone `Comprobación del código` (regla 4, §5 bis).
- Que Cheshire se vaya o se desvanezca: espera otro código.
- Anglicismos y moraleja final (bible/estilo.md).

## Tono
Ironía que se agria: burla al principio, impaciencia después, enfado contenido al final, que aun así le dice dónde mirar. Siempre con su voz (CHE-06).

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$codigo's intentos` 1 (o menos): irritación leve; base «Código Erróneo».
- `$codigo's intentos` 2: más enfado; sin base.
- `$codigo's intentos` 3 o más: enfado y la pista (lo escrito al final del capítulo anterior, tal cual); sin base.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->
(if:$codigo's intentos <= 1)[Cheshire se queda mirando en silencio.
Su sonrisa habitual se desvanece poco a poco, reemplazada por una mueca de desconcierto.

(text-colour:purple)[Cheshire: ] —¿Eh? ¿Estás intentando hacerte la graciosa conmigo?

Suspira con fuerza y cierra los ojos durante unos segundos, como si estuviera conteniendo la frustración.
Cuando los abre de nuevo, la sonrisa vuelve a su rostro, más torcida e inquietante que antes.

(text-colour:purple)[Cheshire: ] —O tal vez… es que tienes demasiado miedo para continuar.]

(else-if:$codigo's intentos is 2)[Cheshire chasquea la lengua. Esta vez no hay desconcierto en su cara, solo una paciencia que se agota.

(text-colour:purple)[Cheshire: ] —¿Otra vez? —ladea la cabeza, despacio—. Eso no lo conozco. No lo conocía antes y no lo voy a conocer ahora.

La oscuridad que la rodea se espesa un poco, como si respirara con ella.

(text-colour:purple)[Cheshire: ] —Vuelve a intentarlo… y esta vez, piensa.]

(else:)[Cheshire ya no sonríe. Se cruza de brazos y tamborilea con los dedos sobre el codo, sin apartar la vista.

(text-colour:purple)[Cheshire: ] —¿De verdad? ¿Esto otra vez?

Suelta un bufido, y durante un instante la oscuridad tiembla a su alrededor. Luego se inclina hacia delante y baja la voz, casi en un susurro.

(text-colour:purple)[Cheshire: ] —Te lo diré una sola vez. Lo que busco estaba escrito al final del camino que acabas de recorrer. Cópialo tal cual lo viste.

Se endereza. La sonrisa vuelve, fina y tensa como un hilo.

(text-colour:purple)[Cheshire: ] —Te espero.]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if:$codigo's intentos <= 1)[Cheshire se queda mirando en silencio. Un silencio que se estira, incómodo.
Su sonrisa habitual se desvanece poco a poco, reemplazada por una mueca de desconcierto.

(text-colour:purple)[Cheshire: ] —¿Eh? ¿Estás intentando hacerte la graciosa conmigo?

Suspira con fuerza y cierra los ojos durante unos segundos, como si estuviera conteniendo la frustración.
Cuando los abre de nuevo, la sonrisa vuelve a su rostro, más torcida e inquietante que antes.

(text-colour:purple)[Cheshire: ] —O tal vez… es que tienes demasiado miedo para continuar.]\
(else-if:$codigo's intentos is 2)[Cheshire chasquea la lengua; el sonido, seco, restalla en la oscuridad. Esta vez no hay desconcierto en su cara, solo una paciencia que se agota.

(text-colour:purple)[Cheshire: ] —¿Otra vez? —ladea la cabeza, despacio—. Eso no lo conozco. No lo conocía antes y no lo voy a conocer ahora.

La oscuridad que la rodea se espesa un poco, como si respirara con ella.

(text-colour:purple)[Cheshire: ] —Vuelve a intentarlo… y esta vez, piensa.]\
(else:)[Cheshire ya no sonríe. Se cruza de brazos y tamborilea con los dedos sobre el codo, un golpeteo leve y constante, sin apartar la vista.

(text-colour:purple)[Cheshire: ] —¿De verdad? ¿Esto otra vez?

Suelta un bufido, y durante un instante la oscuridad tiembla a su alrededor. Luego se inclina hacia delante y baja la voz, casi en un susurro.

(text-colour:purple)[Cheshire: ] —Te lo diré una sola vez. Lo que busco estaba escrito al final del camino que acabas de recorrer. Cópialo tal cual lo viste.

Se endereza. La sonrisa vuelve, fina y tensa como un hilo.

(text-colour:purple)[Cheshire: ] —Te espero.]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Nivel 1: «Un silencio que se estira, incómodo.» (sonido; el silencio con que mira, ya en la narración).
- Nivel 2: «el sonido, seco, restalla en la oscuridad» (sonido; el chasquido de lengua, ya en la narración; la oscuridad de CHE-08).
- Nivel 3: «un golpeteo leve y constante» (sonido; el tamborileo, ya en la narración).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna: DUDA-1 (pista), DUDA-2 (textos por nivel) y DUDA-8 (femenino) las decidió el autor en T-054 y están en «Hechos obligatorios» y «Detalles permitidos».
