---
id: verdad/2/pagina/1
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/2/pagina/1
aprobacion: 2026-12-17
tipo: fragmento
personajes: [samantha, hartmann]
lugares: []
lee_estado: []
escribe_estado: []
salidas: []
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-170, 2026-12-17). Pasaje: «_frag/verdad/2/pagina/1», en shared/verdad/fragmento-2.twee (lo escribe implementacion).
De docs/VERDAD.md: el lector común (shared/logic/verdad.twee) pagina, decide «completo» (llegar a la hoja 2) y suma la Verdad: la hoja no lee ni escribe estado.
Canon: M-11 (forma: grabación de dos sesiones), P-002 Parte 2 (reescrita en T-169), SAM-15, SAM-17, CHE-12, HAR-09; P6; N8 (bible/control-calidad.md).
Texto del autor y decisiones: diseno/verdad/_borrador-fragmento-2.md («Texto del autor», Sesión 1).
El marco (encontrar la grabadora y pulsar play) es del soporte de cada capítulo, no de esta hoja.
Siguiente paso: preparacion-pasaje («Narración», T-171). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha escucha en una cinta su sesión con Hartmann a los 11 años, el día en que en el colegio la llamaron «bicho raro», y lo que él le propuso.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es una **transcripción** de audio: solo diálogo y acotaciones de lo que se oye, en cursiva entre corchetes (*[roce de lápiz sobre papel]*, *[ríe]*). Nada de narrador ni de lo que se ve si nadie lo dice en voz alta (M-11).
- Etiquetas de voz como en el fragmento 1: `Dr. Hartmann:` y `Samantha:`.
- Empieza con la presentación grabada de Hartmann: Samuel Hartmann, 20 de mayo (sin año), con «la señorita Samantha Ward», de **11 años**; le pregunta si le importa que grabe y ella dice que no (SAM-17).
- Los padres lo han llamado por lo que ha pasado hoy en el colegio: la sesión es el mismo día.
- Hartmann la interrumpe por la sudadera gruesa («ya empieza a hacer buen tiempo»). Ella dice que en verano solo lleva guantes, finos, y que la sudadera se la llevó su madre antes de recogerla (CHE-12). Se oye el lápiz de Hartmann.
- Lo de clase, contado por ella: educación física, balón prisionero; Sara recibe un golpe en la cara y llora; Samantha se acerca y le tiende la mano; Victoria, una de las chicas populares, se burla de que **no siente** y la llama **«bicho raro»**; Sara aparta la mano y sale corriendo; el resto del día la señalan y se ríen (P6).
- A la hora de comer fue al baño a estar sola y llorar, y **no le salía**. Quiere ser como las demás. Lo que pasó después **no se dice**: se deduce.
- Se oye algo que se deja sobre la mesa. Hartmann (HAR-09): es como las demás; no ha conocido a nadie con más empatía, y por eso se acercó a Sara; la conoce **desde hace 3 años**; que le cueste expresarse no la hace rara; la música, los dibujos de sus puzzles y los libros nacen de gente que buscaba expresarse; el problema es que su forma **le hace daño**, y nadie quiere eso; hay muchas formas; a él le ayuda escribir (ríe) y le propone **llevar un diario**, o probar con la ropa, los colores o los estilos, a su ritmo; siempre puede apoyarse en los demás.
- Forma de página: contenedor `<div class="pagina-libro">` y una cabecera, como en el fragmento 1. Cabecera: **la fecha**, «20 de mayo» (decidido por el autor, T-171).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Los del texto del autor (borrador): calentamiento en el gimnasio, la fuente, las pelotas de gomaespuma, los cuchicheos, el «solo queremos ayudarte».
- Acotaciones de sonido breves: el lápiz, una pausa, una risa, algo que se deja en la mesa.

## Prohibido
- Contar el daño, el corte o cómo (N8): ni tirita, ni herida, ni instrumento (M-11: el fragmento 2 no nombra ninguno).
- El contagio en la burla (P6).
- Diagnósticos o etiquetas clínicas (M-07, N5).
- Adelantar la hoja 2 (el tinte, el gato de la caja, el mechón, su padre) u otros fragmentos (Justin, el instituto, Cheshire).
- Enlaces o macros de estado: la navegación es del lector y el cierre, del capítulo.

## Tono
Voz de niña de 11 años, seca y en frases cortas, que Hartmann guía con preguntas (nota de estilo del borrador, PROPUESTA). Hartmann cálido, sin sermón, con humor leve.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna. Forma fija (M-11): el mismo texto en cualquier capítulo que muestre el fragmento 2.

## Narración
<!-- Texto del autor (2026-12-17, `diseno/verdad/_borrador-fragmento-2.md`), preparado en T-171: ortografía y puntuación; «10 años» → «11 años» y «2 años» → «tres años» (decisión 3); la burla sin contagio, «que me dejara, que a mí no me dolía nada» (P6, decisión 1); «ajeno» → «ajena»; sin el «no» de «ni… yo, no queremos»; acotaciones de sonido entre corchetes y en cursiva («posiblemente el lápiz» → «roce de lápiz sobre papel»). Cabecera: la fecha (autor, DUDA resuelta en T-171). La voz de la niña se queda como la escribió el autor; la propuesta de una voz más seca con preguntas de Hartmann (borrador, PROPUESTA) no se aplica sin su decisión.
Texto plano: la implementación lo traduce a Harlowe. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>20 de mayo</h3></div>
(text-colour:navy)[Dr. Hartmann:] —Mi nombre es Samuel Hartmann. Hoy es 20 de mayo y me encuentro junto a la señorita Samantha Ward, de 11 años. ¿Te importa que grabe la sesión, Sam?

(text-colour:#7a5c00)[Samantha:] —No, sin problema…

(text-colour:navy)[Dr. Hartmann:] —Gracias, Sam. Bien, tus padres me han llamado y te han traído aquí porque hoy ha ocurrido algo en el colegio. ¿Te gustaría contármelo?

(text-colour:#7a5c00)[Samantha:] —Pues… estaba siendo un día normal…

(text-colour:navy)[Dr. Hartmann:] —Perdona la interrupción, Sam, pero ¿vas normalmente al colegio con esas sudaderas tan gordas? Ya empieza a hacer buen tiempo; debes de pasar mucho calor.

(text-colour:#7a5c00)[Samantha:] —No, normalmente no. En verano solo voy con guantes, pero son finos… La sudadera me la trajo mamá antes de recogerme…

(text-colour:navy)[Dr. Hartmann:] —Entiendo… //[roce de lápiz sobre papel]// Por favor, continúa.

(text-colour:#7a5c00)[Samantha:] —Era un día normal. Hoy tocaba educación física, así que habíamos bajado al gimnasio. Nos habían hecho dar unas pocas vueltas de calentamiento, que dejaron cansados a muchos compañeros: algunos se sentaban en el suelo, otros se sujetaban las rodillas. Yo solo me acerqué a beber agua a la fuente. Después, el resto del tiempo estuvimos jugando a balón prisionero. Ya sabe, tienes unas pelotas de gomaespuma y tienes que tirárselas a los demás, y si te dan, te eliminan. Durante el juego vi cómo una compañera, Sara, se llevaba un golpe en la cara. Pensaba que no sería para tanto, porque las pelotas son blandas, pero la vi tapándose la cara con las manos, con lágrimas, así que me acerqué a ella. Le pregunté si estaba bien y le tendí la mano para ayudarla a ponerse en pie. Sara se quedó mirándome un momento, pero luego pareció que estaba bien y alargó su mano hacia mí… Y entonces empezaron las burlas… Victoria, una de las chicas populares, empezó a decirle que me dejara, que a mí no me dolía nada… que yo era un bicho raro. Entonces Sara apartó su mano de la mía y salió corriendo, diciendo que no quería ser un bicho raro… Victoria y su grupo se fueron riéndose. El resto de las clases solo las veía mirándome y cuchicheando. Me señalaban y volvían a reírse. A la hora de comer fui al baño… Solo quería desahogarme de verdad, un sitio donde estar un rato sola y poder llorar, pero no me salía… Solo quiero ser como las demás…

//[algo se deja sobre una mesa]//

(text-colour:navy)[Dr. Hartmann:] —Sam, eres como las demás. No te pasa nada malo, de verdad. Te conozco desde hace ya tres años, y puedo decirte que no he conocido a nadie con más empatía que tú. ¿Por qué, si no, te acercaste a esa compañera, a Sara? La viste sufrir, sabías que no estaba bien. Reconoces todo lo que pasa a tu alrededor; no eres ajena a eso. Puede que te cueste expresar a los demás lo que quieres, pero eso no te convierte en rara. Piénsalo por un momento: la música, los dibujos de tus puzzles, los libros que tanto te gustan… Todo eso nació de gente que solo buscaba una forma de expresarse, igual que tú. El problema es que la forma que has encontrado de hacerlo, o la que crees que te ayuda a expresar lo que sientes, te hace daño, Sam. Y ni tus padres, ni tus profesores, ni por supuesto yo queremos que te hagas daño. Hay muchas formas de expresar lo que sientes, Sam, te lo aseguro; solo tenemos que encontrar una que se adapte a ti. A mí, por ejemplo, me ayuda escribir, como ves. //[ríe]// Puedes probarlo también: lleva un diario, por ejemplo. O prueba con la ropa; muchas chicas de tu edad juegan con los colores o los estilos. Experimenta a tu ritmo, sin presiones, y recuerda que siempre puedes apoyarte en los demás, Sam. Solo queremos ayudarte.
</div>

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>20 de mayo</h3></div>
//[clic; siseo de la cinta]//

(text-colour:navy)[Dr. Hartmann:] —Mi nombre es Samuel Hartmann. Hoy es 20 de mayo y me encuentro junto a la señorita Samantha Ward, de 11 años. ¿Te importa que grabe la sesión, Sam?

(text-colour:#7a5c00)[Samantha:] —No, sin problema…

(text-colour:navy)[Dr. Hartmann:] —Gracias, Sam. Bien, tus padres me han llamado y te han traído aquí porque hoy ha ocurrido algo en el colegio. ¿Te gustaría contármelo?

(text-colour:#7a5c00)[Samantha:] —Pues… estaba siendo un día normal…

(text-colour:navy)[Dr. Hartmann:] —Perdona la interrupción, Sam, pero ¿vas normalmente al colegio con esas sudaderas tan gordas? Ya empieza a hacer buen tiempo; debes de pasar mucho calor.

(text-colour:#7a5c00)[Samantha:] —No, normalmente no. En verano solo voy con guantes, pero son finos… La sudadera me la trajo mamá antes de recogerme…

(text-colour:navy)[Dr. Hartmann:] —Entiendo… //[roce de lápiz sobre papel]// Por favor, continúa.

(text-colour:#7a5c00)[Samantha:] —Era un día normal. Tocaba educación física. Bajamos al gimnasio.

(text-colour:navy)[Dr. Hartmann:] —¿Y qué hicisteis?

(text-colour:#7a5c00)[Samantha:] —Unas vueltas de calentamiento. Muchos se cansaron. Algunos se sentaron en el suelo. Yo fui a beber agua a la fuente. Luego jugamos a balón prisionero.

(text-colour:navy)[Dr. Hartmann:] —¿Balón prisionero?

(text-colour:#7a5c00)[Samantha:] —Ya sabe. Te tiran pelotas de gomaespuma. Si te dan, te eliminan.

(text-colour:navy)[Dr. Hartmann:] —Entiendo. ¿Y entonces?

(text-colour:#7a5c00)[Samantha:] —A Sara le dieron en la cara. Las pelotas son blandas. Pensé que no sería para tanto. Pero se tapaba la cara con las manos. Lloraba.

(text-colour:navy)[Dr. Hartmann:] —¿Qué hiciste?

(text-colour:#7a5c00)[Samantha:] —Fui hacia ella. Le pregunté si estaba bien. Le tendí la mano para levantarla.

(text-colour:navy)[Dr. Hartmann:] —¿Y ella?

(text-colour:#7a5c00)[Samantha:] —Me miró un momento. Luego alargó la mano… Y Victoria empezó.

(text-colour:navy)[Dr. Hartmann:] —¿Victoria?

(text-colour:#7a5c00)[Samantha:] —Una de las chicas populares. Le dijo que me dejara. Que a mí no me dolía nada… Que yo era un bicho raro.

//[silencio]//

(text-colour:navy)[Dr. Hartmann:] —¿Qué hizo Sara?

(text-colour:#7a5c00)[Samantha:] —Apartó la mano. Salió corriendo. Dijo que no quería ser un bicho raro… Victoria y su grupo se fueron riéndose. El resto de las clases me miraban y cuchicheaban. Me señalaban y se reían.

(text-colour:navy)[Dr. Hartmann:] —¿Y a la hora de comer?

(text-colour:#7a5c00)[Samantha:] —Fui al baño… Quería estar un rato sola. Llorar, de verdad… Pero no me salía. //[pausa]// Solo quiero ser como las demás…

//[un silencio; algo se deja sobre una mesa]//

(text-colour:navy)[Dr. Hartmann:] —Sam, eres como las demás. No te pasa nada malo, de verdad. Te conozco desde hace ya tres años, y puedo decirte que no he conocido a nadie con más empatía que tú. ¿Por qué, si no, te acercaste a esa compañera, a Sara? La viste sufrir, sabías que no estaba bien. Reconoces todo lo que pasa a tu alrededor; no eres ajena a eso. Puede que te cueste expresar a los demás lo que quieres, pero eso no te convierte en rara. Piénsalo por un momento: la música, los dibujos de tus puzzles, los libros que tanto te gustan… Todo eso nació de gente que solo buscaba una forma de expresarse, igual que tú. El problema es que la forma que has encontrado de hacerlo, o la que crees que te ayuda a expresar lo que sientes, te hace daño, Sam. Y ni tus padres, ni tus profesores, ni por supuesto yo queremos que te hagas daño. Hay muchas formas de expresar lo que sientes, Sam, te lo aseguro; solo tenemos que encontrar una que se adapte a ti. A mí, por ejemplo, me ayuda escribir, como ves. //[ríe]// Puedes probarlo también: lleva un diario, por ejemplo. O prueba con la ropa; muchas chicas de tu edad juegan con los colores o los estilos. Experimenta a tu ritmo, sin presiones, y recuerda que siempre puedes apoyarte en los demás, Sam. Solo queremos ayudarte.

//[clic]//
</div>

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- Al empezar, *[clic; siseo de la cinta]*: sonido de la grabadora al arrancar.
- «un silencio» antes de que algo se deje sobre la mesa (la acotación del autor era «algo se deja sobre una mesa»).
- Al terminar la sesión, *[clic]*: la grabación se detiene.
- **Voz seca (elegida por el autor, 2026-12-17, T-173):** el relato de clase de Samantha, partido en frases cortas, con los mismos hechos y en el mismo orden. Se cae «solo quería desahogarme de verdad» por «Llorar, de verdad», y lo de «tenía lágrimas» por «Lloraba».
- **Líneas nuevas de Hartmann** que guían el relato: «¿Y qué hicisteis?», «¿Balón prisionero?», «Entiendo. ¿Y entonces?», «¿Qué hiciste?», «¿Y ella?», «¿Victoria?», «¿Qué hizo Sara?», «¿Y a la hora de comer?».
- Acotaciones *[silencio]*, tras «bicho raro», y *[pausa]*, antes de «Solo quiero ser como las demás…».

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
- **Maquetación de la transcripción (resuelta, autor, 2026-12-17, T-173):** cada intervención de la cinta va separada por una línea vacía. Es una excepción a EST-02 escrita en `bible/estilo.md`.
- **Voz de la niña (resuelta, autor, 2026-12-17, T-173):** la versión seca, con preguntas de Hartmann (ver AÑADIDOS).
