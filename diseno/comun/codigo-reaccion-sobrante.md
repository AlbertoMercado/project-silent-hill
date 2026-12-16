---
id: comun/codigo-reaccion-sobrante
capitulo: comun
estado: implementada
pasaje: _frag/codigo/reaccion/sobrante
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
Esqueleto de diseno-capitulos (T-054, 2026-12-02). Pasaje: «_frag/codigo/reaccion/sobrante», en shared/comun/codigo_reacciones.twee (lo escribe implementacion, T-055).
De docs/CODIGO-ENCADENADO.md §2, §5 y §5 bis y de shared/juego/codigo_reaccion.twee: dónde vive y cómo se llama; que la elige `Comprobación del código` cuando `$codigo's resultado` es `sobrante` (más partes de las que tocan; se decide antes de mirar las palabras); que `$codigo's intentos` ya cuenta este fallo (el primero es 1) y acumula todos los no válidos de la partida; que debajo van el añadido del capítulo (`_frag/capN/codigo/sobrante`, si existe) y la salida; que el código aún no se ha aplicado.
De diseno/cap3/diseno.md: D-32 (tabla e «Intentos») y D-46. Canon: CHE-06, CHE-08, CHE-11, M-04, M-06, M-07, M-11, EST-01; C5 y N1 (bible/control-calidad.md); bible/estilo.md (formato del diálogo, anglicismos, moraleja).
Texto base: ninguno. El .twee no distinguía el código sobrante (iba a «Código Erróneo»).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor; T-075). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
El lector le trae más de lo que pidió: Cheshire lo rechaza y quiere solo lo que apareció al final del capítulo anterior; con cada fallo se enfada más, y desde el tercero dice dónde buscarlo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se ve cuando el código tiene más partes de las que tocan (`sobrante`, docs/CODIGO-ENCADENADO.md §2): en el cap. 3, más de una palabra (por ejemplo, un código del cap. 4 o un «_» de más). Un código con partes de más es un error aunque su principio sea válido (autor, 2026-11-10). La elige `Comprobación del código`, no la reacción.
- Le traen más de lo que pide: solo quiere lo que apareció al final del capítulo anterior, ni más ni menos (D-32, generalizado: decidido por el autor, T-054, DUDA-3 a). No deja pasar y no desaparece.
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
- Que sospeche que el lector viene de más adelante o se ha inventado algo, siempre como pregunta irónica, sin afirmarlo (CHE-06).

## Prohibido
- Contar cuántas palabras o partes tiene el código («una palabra», «dos de más»): desde el cap. 4 el código tiene varias, y la reacción es la misma en todos los capítulos (decidido por el autor, T-054, DUDA-3 a).
- Adelantar o insinuar la Verdad o quién es Cheshire (C5: CHE-09, CHE-10, CHE-12…CHE-15; M-11).
- Explicar dónde ocurre el juego o qué es Cheshire, o usar etiquetas clínicas (M-06, M-07).
- Tecnicismos en boca de Cheshire: «eslabón», «posición», «tabla», «validar», «resultado», «guion bajo» (D-32).
- Nada propio de un capítulo: ni el número de capítulo, ni lugares (la «habitación» de Recapitulación), ni objetos (el papel), ni personajes, ni el soporte donde apareció el código ni quién lo dio (el papel de Hartmann en el cap. 2, los arañazos del epílogo del cap. 3). Lo propio de un capítulo va en su añadido `_frag/capN/codigo/sobrante` (§5 bis); el cap. 3 no tiene (D-46).
- Leer `$estado` o variar con la afinidad (CHE-11): el código aún no se ha aplicado (`_frag/codigo/aplicar` va dentro del enlace de salida), así que `$estado` no es todavía el de este capítulo.
- Enlaces, `(goto:)`, `(set:)` o cualquier cambio de estado: la salida la pone `Comprobación del código` (regla 4, §5 bis).
- Que Cheshire se vaya o se desvanezca: espera otro código.
- Anglicismos y moraleja final (bible/estilo.md).

## Tono
Ironía ante el exceso («¿y todo esto?») que se agria nivel a nivel; enfado contenido al final, que aun así le dice dónde mirar. Siempre con su voz (CHE-06).

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$codigo's intentos` 1 (o menos): irritación leve; sin base.
- `$codigo's intentos` 2: más enfado; sin base.
- `$codigo's intentos` 3 o más: enfado y la pista (lo escrito al final del capítulo anterior, tal cual); sin base.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->
(if:$codigo's intentos <= 1)[Cheshire arquea las cejas y suelta una risita.

(text-colour:purple)[Cheshire: ] —Vaya, vaya… ¿y todo esto? —recorre el código con la mirada, de un extremo a otro—. Te pedí lo que tenías, no todo lo que se te ocurriera por el camino.

Se inclina hacia delante, con los ojos entornados y la sonrisa intacta.

(text-colour:purple)[Cheshire: ] —¿O es que vienes de más adelante y no me lo has contado?]

(else-if:$codigo's intentos is 2)[Esta vez la risita no llega. Cheshire aparta la mirada del código como quien aparta un plato que no ha pedido.

(text-colour:purple)[Cheshire: ] —Otra vez de más. ¿Qué es todo esto? ¿Te lo has inventado?

La oscuridad se encoge a su alrededor, apretada, como si contuviera el aliento.

(text-colour:purple)[Cheshire: ] —Lo que te pedí. Nada más. ¿Tan difícil es?]

(else:)[Cheshire da un paso hacia delante. Sus ojos brillan en la oscuridad, sin rastro de juego.

(text-colour:purple)[Cheshire: ] —Basta de adornos. Quiero lo último que leíste antes de venir. Lo último, ¿entiendes? Tal cual estaba escrito —hace una pausa—. Ni más… ni menos.

Se queda inmóvil, con los brazos caídos a los costados, esperando.

(text-colour:purple)[Cheshire: ] —Cuando quieras.]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if:$codigo's intentos <= 1)[Cheshire arquea las cejas y suelta una risita, aguda y breve.

(text-colour:purple)[Cheshire: ] —Vaya, vaya… ¿y todo esto? —recorre el código con la mirada, de un extremo a otro—. Te pedí lo que tenías, no todo lo que se te ocurriera por el camino.

Se inclina hacia delante, con los ojos entornados y la sonrisa intacta.

(text-colour:purple)[Cheshire: ] —¿O es que vienes de más adelante y no me lo has contado?]\
(else-if:$codigo's intentos is 2)[Esta vez la risita no llega; solo un resoplido por la nariz. Cheshire aparta la mirada del código como quien aparta un plato que no ha pedido.

(text-colour:purple)[Cheshire: ] —Otra vez de más. ¿Qué es todo esto? ¿Te lo has inventado?

La oscuridad se encoge a su alrededor, apretada, como si contuviera el aliento.

(text-colour:purple)[Cheshire: ] —Lo que te pedí. Nada más. ¿Tan difícil es?]\
(else:)[Cheshire da un paso hacia delante, y con ella avanza un frío que antes no estaba. Sus ojos brillan en la oscuridad, sin rastro de juego.

(text-colour:purple)[Cheshire: ] —Basta de adornos. Quiero lo último que leíste antes de venir. Lo último, ¿entiendes? Tal cual estaba escrito —hace una pausa—. Ni más… ni menos.

Se queda inmóvil, con los brazos caídos a los costados, esperando.

(text-colour:purple)[Cheshire: ] —Cuando quieras.]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Nivel 1: «aguda y breve» (sonido; la risita, ya en la narración).
- Nivel 2: «solo un resoplido por la nariz» (sonido; en lugar de la risita que no llega).
- Nivel 3: «y con ella avanza un frío que antes no estaba» (temperatura; el paso hacia delante, ya en la narración). No presupone lugar.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna: DUDA-1 (pista), DUDA-2 (textos por nivel) y DUDA-3 (no contar palabras) las decidió el autor en T-054 y están en «Hechos obligatorios» y «Prohibido».
