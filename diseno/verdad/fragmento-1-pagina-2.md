---
id: verdad/1/pagina/2
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/1/pagina/2
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, hartmann]
lugares: []
lee_estado: []
escribe_estado: []
salidas: []
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-049, 2026-12-02). Pasaje: «_frag/verdad/1/pagina/2», en shared/verdad/fragmento-1.twee (lo escribe implementacion, T-029).
De docs/VERDAD.md: dónde vive el texto, el nombre del pasaje y que el lector común (shared/logic/verdad.twee) pagina, decide «completo» y suma la Verdad: la página no lee ni escribe estado.
De diseno/cap3/diseno.md: D-15, D-18 y V-1…V-5. Canon: M-11, SAM-07, SAM-13, SAM-14, SAM-15, HAR-07, MAR-06; N8 (bible/control-calidad.md).
Lo que es del cap. 3 (Consulta Archivador, Expediente, Expediente Completo e Incompleto, Marta, cierre de la consulta) está en diseno/cap3/fichas/.
Siguiente paso: preparacion-pasaje («Narración»). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Con los puzzles en la consulta, Hartmann ve que terminar algo no le provoca nada a Samantha, y los padres le cuentan que no comparte la emoción de los demás.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Base: «Página 2» del `.twee` de `Capitulo 3/deployment/` (D-18), sin cambiar nada salvo las erratas: «se centro» → «se centró» y «las observo» → «las observó» (T-029), y las que señale `tools/revisar_texto.py`. Su AVISO de adverbios en -mente lo decide el autor; no se reescribe.
- Hartmann lleva varios puzzles a la consulta y le dice que no tienen por qué hablar.
- Ella lo mira en silencio, deja el diván, elige una caja con calma y vuelca las piezas «como si cada fragmento fuera algo delicado que no debía romperse»; las ensambla sin inmutarse por su presencia.
- Hartmann sale a hablar con los padres: nerviosos, nunca notaron nada (una niña //“buena”//, obediente) hasta que una profesora pidió una tutoría: en celebraciones y dinámicas de grupo Samantha no participa, solo observa. Desde entonces se fijaron, y era cierto.
- Al volver, ella casi ha terminado; él se sienta en el suelo a su lado y le pregunta qué siente al acabar un puzzle, si le hace feliz; ella no muestra gesto alguno.
- Él afina: ¿aplaude, salta, se lo enseña a sus padres? Ella coloca la última pieza, comprueba que todo encaja, mira las otras cajas y elige otra: «Simplemente cojo otro nuevo», en tono solemne.
- Conclusión de Hartmann: comprende la acción, la meta y el resultado, pero no conecta con la emoción de completar un logro.
- Forma de página del `.twee`, dentro de la propia página (decidido por el autor, T-049, DUDA-3 a): contenedor `<div class="pagina-libro">` con la cabecera `<div class="normas-juego"><h3>Página 2</h3></div>`. Es la forma del expediente; los fragmentos en diario tendrán la suya.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Ninguno nuevo. El texto es canon (D-18; M-11: el fragmento se escribe una sola vez y con una sola forma): solo se corrigen erratas. La «Narración enriquecida» es la «Narración» con las erratas corregidas, y AÑADIDOS: Ninguno.

## Prohibido
- Cambiar la voz de Hartmann (primera persona, en pasado: es su expediente; M-11), los hechos o su orden (D-18).
- Nada de otros fragmentos ni de la historia posterior (SAM-11, SAM-15 salvo los 8 años; Justin, Cheshire, las cuchillas del padre, el hospital actual).
- Diagnósticos o etiquetas clínicas (M-07). Las palabras de los padres entre comillas y en cursiva se quedan como cita.
- Enlaces o macros de estado: la navegación es del lector (`_frag/verdad/navegacion`) y el cierre, del capítulo.
- Adelantar lo de la página 3.

## Tono
Voz de un psiquiatra joven que recuerda con calidez y sobriedad; desconcierto contenido.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna. Forma fija (M-11): el mismo texto en cualquier capítulo que muestre el fragmento 1.

## Narración
<!-- Texto del autor (T-068): «Página 2» de `Capitulo 3/deployment/`, con su contenedor y su cabecera (DUDA-3 a de T-049), sin más cambios que las erratas de T-029: «se centro» → «se centró» y «las observo» → «las observó» (D-18, M-11). `revisar_texto.py` no señala otras. Su AVISO de adverbios en -mente se queda: el texto es canon (autor). Aprobado por el autor (2026-12-10).
Texto plano: la implementación lo traduce a Harlowe. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>Página 2</h3></div>
En una de las sesiones decidí introducir varios puzzles en la consulta. Le expliqué a Samantha que no teníamos por qué hablar de nada en particular, que podía relajarse simplemente resolviéndolos si así lo prefería.
La niña me miró unos instantes en silencio, se levantó del diván y se acercó a la mesa. Examinó las cajas con calma hasta escoger una. Luego volcó las piezas con cuidado, como si cada fragmento fuera algo delicado que no debía romperse, y comenzó a ensamblarlas una a una, sin inmutarse por mi presencia.
Aproveché aquel momento para salir de la sala y conversar brevemente con sus padres. Les pregunté si habían observado algún comportamiento inusual en ella. Algo nerviosos, me confesaron que no: siempre había sido una niña //“buena”//, obediente, sin problemas. Hasta que una profesora del colegio pidió una tutoría. Les comentó que, en celebraciones o dinámicas grupales, Samantha parecía completamente ajena a la emoción compartida. No participaba en risas, juegos o festejos, simplemente observaba. Desde entonces habían comenzado a fijarse más… y descubrieron que era cierto: su hija nunca parecía transmitir emoción alguna.
Al regresar a la consulta, encontré a Samantha a punto de terminar el puzzle. Me senté en el suelo junto a ella.

(text-colour:navy)[Dr. Hartmann:] —Ya casi lo has terminado. Es impresionante, Sam —le dije—. Dime, ¿qué sientes cuando acabas un puzzle? ¿Te hace feliz, quizá?

Ella giró el rostro hacia mí. Su expresión permaneció imperturbable. Parecía buscar una respuesta, pero sin mostrar gesto alguno que diera pista de lo que ocurría en su interior.
Intenté afinar la pregunta:

(text-colour:navy)[Dr. Hartmann:] —¿Y qué haces cuando lo terminas? ¿Aplaudes? ¿Saltas? ¿Se lo enseñas a tus padres?

En ese momento colocó la última pieza. Observó la imagen completa unos segundos, asegurándose de que todo encajaba. Luego se centró en el resto de cajas de puzzle, las observó un momento y eligió otra.

(text-colour:#7a5c00)[Samantha:] —Simplemente cojo otro nuevo —respondió con un tono solemne, sin emoción alguna.

Ese fue, para mí, un indicio claro: Samantha comprendía la acción, la meta, el resultado… pero no parecía conectar con la experiencia emocional que se le atribuye a completar un logro.
</div>

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>Página 2</h3></div>
En una de las sesiones decidí introducir varios puzzles en la consulta. Le expliqué a Samantha que no teníamos por qué hablar de nada en particular, que podía relajarse simplemente resolviéndolos si así lo prefería.
La niña me miró unos instantes en silencio, se levantó del diván y se acercó a la mesa. Examinó las cajas con calma hasta escoger una. Luego volcó las piezas con cuidado, como si cada fragmento fuera algo delicado que no debía romperse, y comenzó a ensamblarlas una a una, sin inmutarse por mi presencia.
Aproveché aquel momento para salir de la sala y conversar brevemente con sus padres. Les pregunté si habían observado algún comportamiento inusual en ella. Algo nerviosos, me confesaron que no: siempre había sido una niña //“buena”//, obediente, sin problemas. Hasta que una profesora del colegio pidió una tutoría. Les comentó que, en celebraciones o dinámicas grupales, Samantha parecía completamente ajena a la emoción compartida. No participaba en risas, juegos o festejos, simplemente observaba. Desde entonces habían comenzado a fijarse más… y descubrieron que era cierto: su hija nunca parecía transmitir emoción alguna.
Al regresar a la consulta, encontré a Samantha a punto de terminar el puzzle. Me senté en el suelo junto a ella.

(text-colour:navy)[Dr. Hartmann:] —Ya casi lo has terminado. Es impresionante, Sam —le dije—. Dime, ¿qué sientes cuando acabas un puzzle? ¿Te hace feliz, quizá?

Ella giró el rostro hacia mí. Su expresión permaneció imperturbable. Parecía buscar una respuesta, pero sin mostrar gesto alguno que diera pista de lo que ocurría en su interior.
Intenté afinar la pregunta:

(text-colour:navy)[Dr. Hartmann:] —¿Y qué haces cuando lo terminas? ¿Aplaudes? ¿Saltas? ¿Se lo enseñas a tus padres?

En ese momento colocó la última pieza. Observó la imagen completa unos segundos, asegurándose de que todo encajaba. Luego se centró en el resto de cajas de puzzle, las observó un momento y eligió otra.

(text-colour:#7a5c00)[Samantha:] —Simplemente cojo otro nuevo —respondió con un tono solemne, sin emoción alguna.

Ese fue, para mí, un indicio claro: Samantha comprendía la acción, la meta, el resultado… pero no parecía conectar con la experiencia emocional que se le atribuye a completar un logro.
</div>

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
