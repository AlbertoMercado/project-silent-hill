---
id: comun/codigo-reaccion-vacio
capitulo: comun
estado: implementada
pasaje: _frag/codigo/reaccion/vacio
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
Esqueleto de diseno-capitulos (T-054, 2026-12-02). Pasaje: «_frag/codigo/reaccion/vacio», en shared/comun/codigo_reacciones.twee (lo escribe implementacion, T-055).
De docs/CODIGO-ENCADENADO.md §2, §5 y §5 bis y de shared/juego/codigo_reaccion.twee: dónde vive y cómo se llama; que la elige `Comprobación del código` cuando `$codigo's resultado` es `vacio` (nada escrito, o solo espacios); que `$codigo's intentos` ya cuenta este fallo (el primero es 1) y acumula todos los no válidos de la partida; que debajo van el añadido del capítulo (`_frag/capN/codigo/vacio`, si existe) y la salida; que el código aún no se ha aplicado.
De diseno/cap3/diseno.md: D-32 (tabla e «Intentos») y D-46. Canon: CHE-06, CHE-08, CHE-11, M-04, M-06, M-07, M-11, EST-01; C5 y N1 (bible/control-calidad.md); bible/estilo.md (formato del diálogo, anglicismos, moraleja).
Texto base: ninguno. El .twee no distinguía el código vacío (iba a «Código Erróneo»).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor; T-075). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
El lector no le ha dicho nada: Cheshire se impacienta y vuelve a pedir el código; con cada fallo se enfada más, y desde el tercero dice dónde buscarlo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se ve cuando no se ha escrito nada, o solo espacios (`vacio`, docs/CODIGO-ENCADENADO.md §2). La elige `Comprobación del código`, no la reacción.
- Impaciencia: no le han dicho nada, y vuelve a pedirlo (D-32). No deja pasar y no desaparece.
- Tres niveles según `$codigo's intentos`, que cuenta todos los códigos no válidos de la partida, este incluido: vacío, sobrante y erróneo suman en el mismo contador (D-32):
  - **1:** irritación leve.
  - **2:** más enfado.
  - **3 o más:** sigue enfadada, pero dice dónde está el código: lo que apareció escrito al final del capítulo anterior, tal cual (D-32). Sin nombrar el soporte ni quién lo dio (ver «Prohibido»). Cada reacción da la pista a su manera, con su propio texto: no hay fragmento de pista común (decidido por el autor, T-054, DUDA-1 a).
- Cada nivel tiene texto propio de esta reacción, distinto del de las otras dos (vacío, sobrante, erróneo): nueve textos en total, sin niveles compartidos (decidido por el autor, T-054, DUDA-2 a).
- Los niveles son variantes dentro del mismo pasaje (regla 7), con un solo nivel de anidación y cada macro en su línea (regla 3):
  `(if:$codigo's intentos <= 1)[…]` · `(else-if:$codigo's intentos is 2)[…]` · `(else:)[…]`.
  Lo que sea igual en los tres niveles va fuera de los `(if:)`, una sola vez. «Narración enriquecida» lleva este markup tal cual (`tools/comprobar_pasaje.py` compara texto y markup).
- Habla al lector, no a Samantha, como en la escena que pide el código (CHE-08). Diálogo con el formato de estilo.md: `(text-colour:purple)[Cheshire: ] —…`. Narración en presente (EST-01).
- No tiene enlaces ni cambia estado. Termina con Cheshire esperando: justo debajo, `Comprobación del código` pone «Introducir código de nuevo».

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Gestos y voz de CHE-06 (ironía, preguntas, frases abiertas, canturreo); la oscuridad que la rodea (CHE-08).

## Prohibido
- Adelantar o insinuar la Verdad o quién es Cheshire (C5: CHE-09, CHE-10, CHE-12…CHE-15; M-11).
- Explicar dónde ocurre el juego o qué es Cheshire, o usar etiquetas clínicas (M-06, M-07).
- Tecnicismos en boca de Cheshire: «eslabón», «posición», «tabla», «validar», «resultado» (D-32).
- Nada propio de un capítulo: ni el número de capítulo, ni lugares (la «habitación» de Recapitulación), ni objetos (el papel), ni personajes, ni el soporte donde apareció el código ni quién lo dio (el papel de Hartmann en el cap. 2, los arañazos del epílogo del cap. 3), ni «una palabra» (desde el cap. 4 el código tiene varias). Lo propio de un capítulo va en su añadido `_frag/capN/codigo/vacio` (§5 bis); el cap. 3 no tiene (D-46).
- Leer `$estado` o variar con la afinidad (CHE-11): el código aún no se ha aplicado (`_frag/codigo/aplicar` va dentro del enlace de salida), así que `$estado` no es todavía el de este capítulo.
- Enlaces, `(goto:)`, `(set:)` o cualquier cambio de estado: la salida la pone `Comprobación del código` (regla 4, §5 bis).
- Que Cheshire se vaya o se desvanezca: espera otro código.
- Anglicismos y moraleja final (bible/estilo.md).

## Tono
Impaciencia juguetona que se agria: burla al principio, enfado contenido al final, que aun así le dice dónde mirar. Siempre con su voz (CHE-06).

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$codigo's intentos` 1 (o menos): irritación leve; sin base.
- `$codigo's intentos` 2: más enfado; sin base.
- `$codigo's intentos` 3 o más: enfado y la pista (lo escrito al final del capítulo anterior, tal cual); sin base.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->
(if:$codigo's intentos <= 1)[Cheshire espera. Al cabo de un momento, ladea la cabeza y se lleva una mano a la oreja, exagerando el gesto.

(text-colour:purple)[Cheshire: ] —¿Hola? ¿Hay alguien ahí? —canturrea—. Creo que se te ha olvidado algo… como decirme algo.

Da un saltito y se balancea sobre los talones, sin dejar de sonreír.

(text-colour:purple)[Cheshire: ] —Venga, que no muerdo… mucho.]

(else-if:$codigo's intentos is 2)[El canturreo se corta de golpe. Cheshire se queda quieta, con la cabeza inclinada, y su sonrisa se estrecha.

(text-colour:purple)[Cheshire: ] —¿Otra vez nada? —suelta una risa corta, sin ganas—. El silencio no me lleva a ninguna parte, ¿sabes? Y a ti tampoco.

La oscuridad se arremolina a sus pies, inquieta.

(text-colour:purple)[Cheshire: ] —Dímelo. Ahora.]

(else:)[Cheshire suelta un suspiro largo, teatral, y se deja caer sentada en la oscuridad, con la barbilla apoyada en las manos.

(text-colour:purple)[Cheshire: ] —Está bien. Te lo pondré fácil, ya que tú no pones nada de tu parte —levanta un dedo—. Al terminar, apareció algo escrito. Justo al final, antes de llegar aquí. Eso es lo que quiero. Cópialo tal cual.

No sonríe. Solo mira, y espera.

(text-colour:purple)[Cheshire: ] —No me hagas esperar más.]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if:$codigo's intentos <= 1)[Cheshire espera. Nada rompe el silencio. Al cabo de un momento, ladea la cabeza y se lleva una mano a la oreja, exagerando el gesto.

(text-colour:purple)[Cheshire: ] —¿Hola? ¿Hay alguien ahí? —canturrea—. Creo que se te ha olvidado algo… como decirme algo.

Da un saltito y se balancea sobre los talones, sin dejar de sonreír.

(text-colour:purple)[Cheshire: ] —Venga, que no muerdo… mucho.]\
(else-if:$codigo's intentos is 2)[El canturreo se corta de golpe. Cheshire se queda quieta, con la cabeza inclinada, y su sonrisa se estrecha.

(text-colour:purple)[Cheshire: ] —¿Otra vez nada? —suelta una risa corta, sin ganas—. El silencio no me lleva a ninguna parte, ¿sabes? Y a ti tampoco.

La oscuridad se arremolina a sus pies, inquieta, con un rumor apenas audible.

(text-colour:purple)[Cheshire: ] —Dímelo. Ahora.]\
(else:)[Cheshire suelta un suspiro largo, teatral, y se deja caer sentada en la oscuridad, sin hacer ningún ruido, con la barbilla apoyada en las manos.

(text-colour:purple)[Cheshire: ] —Está bien. Te lo pondré fácil, ya que tú no pones nada de tu parte —levanta un dedo—. Al terminar, apareció algo escrito. Justo al final, antes de llegar aquí. Eso es lo que quiero. Cópialo tal cual.

No sonríe. Solo mira, y espera.

(text-colour:purple)[Cheshire: ] —No me hagas esperar más.]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Nivel 1: «Nada rompe el silencio.» (sonido; la espera de Cheshire, ya en la narración).
- Nivel 2: «con un rumor apenas audible» (sonido; la oscuridad que se arremolina, ya en la narración).
- Nivel 3: «sin hacer ningún ruido» (sonido; al dejarse caer sentada en la oscuridad, ya en la narración).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna: DUDA-1 (pista) y DUDA-2 (textos por nivel) las decidió el autor en T-054 y están en «Hechos obligatorios». «Nuevo código» del `.twee` no es base de esta reacción: es la variante de reintento de Recapitulación (DUDA-10 a).
