---
id: verdad/1/pagina/3
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/1/pagina/3
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, hartmann, marta]
lugares: []
lee_estado: []
escribe_estado: []
salidas: []
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-049, 2026-12-02). Pasaje: «_frag/verdad/1/pagina/3», en shared/verdad/fragmento-1.twee (lo escribe implementacion, T-029).
De docs/VERDAD.md: dónde vive el texto, el nombre del pasaje y que el lector común (shared/logic/verdad.twee) pagina, decide «completo» y suma la Verdad: la página no lee ni escribe estado. Es la última página: llegar a ella marca la lectura como completa (V-2), y eso lo hace el lector, no la página.
De diseno/cap3/diseno.md: D-15, D-18 y V-1…V-5. Canon: M-11, SAM-07, SAM-13, SAM-14, SAM-15, HAR-07, MAR-06; N8 (bible/control-calidad.md).
Lo que es del cap. 3 (Consulta Archivador, Expediente, Expediente Completo e Incompleto, Marta, cierre de la consulta) está en diseno/cap3/fichas/.
Siguiente paso: preparacion-pasaje («Narración»). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
El relato de los padres: Samantha percibe la tristeza de su madre, se hiere para ser «como los demás» y, por primera vez, sonríe.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Base: «Página 3» del `.twee` de `Capitulo 3/deployment/` (D-18), sin cambiar nada salvo las erratas: «Todo habia comenzado» → «Todo había comenzado» (T-029) y las que señale `tools/revisar_texto.py`.
- El teléfono suena de madrugada; la madre, alterada, apenas articula; Hartmann los cita a primera hora.
- Al llegar ya están allí. Su secretaria, Marta, los atiende en la recepción y ha hecho pasar a la niña a la sala de consultas; él se lo agradece porque quiere hablar antes con los padres (MAR-06).
- La tarde anterior, en el coche, jugando con un cubo de puzzles que él le prestó, Samantha pregunta con voz serena si ha hecho //“algo malo”//, y dice que vio a su madre triste //“por todo lo que ocurría”//.
- Reflexión de Hartmann: no es ajena a las emociones; las percibe en los demás. Lo que no puede —o no quiere— es manifestarlas.
- Esa noche la madre se corta con un cuchillo pelando zanahorias y va al baño a desinfectarse; al volver encuentra a Samantha hundiéndose el cuchillo en su propio brazo.
- La herida es superficial, «apenas un hilo rojo en la piel». La madre le quita el cuchillo; Samantha no llora ni se queja: sonríe. «Estoy bien, mamá. Ahora soy como los demás» (SAM-07).
- A Hartmann el relato le hiela la sangre. En la consulta la encuentra como siempre, en el diván mirando por la ventana; al girarse, tiene una amplia sonrisa, y le saluda antes de que él hable: «Hola, doctor».
- Cierre: «No sé cómo describirlo. Algo dentro de Samantha había cambiado. Y lo cierto es que no sé si para bien.»
- Forma de página del `.twee`, dentro de la propia página (decidido por el autor, T-049, DUDA-3 a): contenedor `<div class="pagina-libro">` con la cabecera `<div class="normas-juego"><h3>Página 3</h3></div>`. Es la forma del expediente; los fragmentos en diario tendrán la suya.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Ninguno nuevo. El texto es canon (D-18; M-11: el fragmento se escribe una sola vez y con una sola forma): solo se corrigen erratas. La «Narración enriquecida» es la «Narración» con las erratas corregidas, y AÑADIDOS: Ninguno.

## Prohibido
- Cambiar la voz de Hartmann (primera persona, en pasado: es su expediente; M-11), los hechos o su orden (D-18).
- Nada de otros fragmentos ni de la historia posterior (SAM-11, SAM-15 salvo los 8 años; Justin, Cheshire, las cuchillas del padre, el hospital actual).
- Diagnósticos o etiquetas clínicas (M-07). Las palabras de los padres entre comillas y en cursiva se quedan como cita.
- Enlaces o macros de estado: la navegación es del lector (`_frag/verdad/navegacion`) y el cierre, del capítulo.
- Contar el daño más allá de lo que dice el texto: lo que ve la madre y el después, nunca más detalle del cómo ni regodeo (N8; M-11: «nunca el cómo del daño»).
- El quejido imitado de la madre (SAM-15: solo para quien escribe): no aparece ni se insinúa.
- Precisar qué brazo era: el texto dice «su propio brazo», y no debe apuntar al antebrazo derecho de las heridas reflejadas (M-15).
- Ampliar a Marta más allá de la secretaria que atiende a los padres (MAR-06).

## Tono
Voz de un psiquiatra joven que recuerda con calidez y sobriedad; desconcierto contenido.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna. Forma fija (M-11): el mismo texto en cualquier capítulo que muestre el fragmento 1.

## Narración
<!-- Texto del autor (T-068): «Página 3» de `Capitulo 3/deployment/`, con su contenedor y su cabecera (DUDA-3 a de T-049), sin más cambios que las erratas de T-029: «Todo habia comenzado» → «Todo había comenzado» (D-18, M-11). `revisar_texto.py` no señala otras. Aprobado por el autor (2026-12-10).
Texto plano: la implementación lo traduce a Harlowe. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>Página 3</h3></div>
El teléfono retumbó en la madrugada. Con los ojos aún cerrados, respondí medio dormido. Al otro lado, la voz de la madre de Samantha estaba completamente alterada. Apenas podía articular palabra; cada frase era un tropiezo desesperado. Su angustia era tan evidente que decidí citarlos para la mañana siguiente, a primera hora.
Cuando llegué al hospital, ya estaban allí. Mi secretaria, Marta, les atendía en la recepción. No había rastro de la niña. Marta me indicó que la había hecho pasar directamente a la sala de consultas. Le agradecí el gesto: necesitaba hablar primero con los padres.
Lo que me relataron aún hoy me resulta difícil de procesar.

Todo había comenzado en el viaje de vuelta a casa, la tarde anterior. Samantha iba en el asiento trasero jugando con un pequeño cubo de puzzles que yo mismo le había prestado. De repente, les preguntó con voz serena si había hecho //“algo malo”//. Sus padres, desconcertados, le respondieron que no, que por qué decía eso. Y la niña contestó algo que los dejó helados: aseguró haber visto a su madre triste //“por todo lo que ocurría”//.

Aquello me hizo reflexionar: Samantha no era ajena a las emociones. Era capaz de percibirlas en los demás. Lo que no podía —o no quería— era manifestarlas en sí misma.
Pero lo que me contaron a continuación resultó aún más inquietante.

Esa misma noche, mientras la madre preparaba la cena, se cortó con un cuchillo al pelar unas zanahorias. Fue al baño a desinfectarse con rapidez y, al regresar a la cocina, encontró a Samantha con el cuchillo en las manos. La niña lo hundía en su propio brazo.
La herida era superficial, apenas un hilo rojo en la piel. La madre corrió a arrebatarle el cuchillo, temblando de miedo. Y entonces ocurrió lo más perturbador: Samantha no lloraba, no se quejaba. Sonreía.
Le dijo con una calma desconcertante:

(text-colour:#7a5c00)[Samantha:] —Estoy bien, mamá. Ahora soy como los demás.

Escuchar ese relato me heló la sangre.
Al entrar después a la sala de consultas, la encontré como siempre: sentada en el diván, mirando por la ventana. Al escuchar la puerta, se giró hacia mí. Durante un instante creí que vería el rostro inexpresivo de siempre. Pero no.
En su cara había una amplia sonrisa.

(text-colour:#7a5c00)[Samantha:] —Hola, doctor —me saludó antes de que pudiera decir palabra.

No sé cómo describirlo.
Algo dentro de Samantha había cambiado. Y lo cierto es que no sé si para bien.
</div>

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>Página 3</h3></div>
El teléfono retumbó en la madrugada. Con los ojos aún cerrados, respondí medio dormido. Al otro lado, la voz de la madre de Samantha estaba completamente alterada. Apenas podía articular palabra; cada frase era un tropiezo desesperado. Su angustia era tan evidente que decidí citarlos para la mañana siguiente, a primera hora.
Cuando llegué al hospital, ya estaban allí. Mi secretaria, Marta, les atendía en la recepción. No había rastro de la niña. Marta me indicó que la había hecho pasar directamente a la sala de consultas. Le agradecí el gesto: necesitaba hablar primero con los padres.
Lo que me relataron aún hoy me resulta difícil de procesar.

Todo había comenzado en el viaje de vuelta a casa, la tarde anterior. Samantha iba en el asiento trasero jugando con un pequeño cubo de puzzles que yo mismo le había prestado. De repente, les preguntó con voz serena si había hecho //“algo malo”//. Sus padres, desconcertados, le respondieron que no, que por qué decía eso. Y la niña contestó algo que los dejó helados: aseguró haber visto a su madre triste //“por todo lo que ocurría”//.

Aquello me hizo reflexionar: Samantha no era ajena a las emociones. Era capaz de percibirlas en los demás. Lo que no podía —o no quería— era manifestarlas en sí misma.
Pero lo que me contaron a continuación resultó aún más inquietante.

Esa misma noche, mientras la madre preparaba la cena, se cortó con un cuchillo al pelar unas zanahorias. Fue al baño a desinfectarse con rapidez y, al regresar a la cocina, encontró a Samantha con el cuchillo en las manos. La niña lo hundía en su propio brazo.
La herida era superficial, apenas un hilo rojo en la piel. La madre corrió a arrebatarle el cuchillo, temblando de miedo. Y entonces ocurrió lo más perturbador: Samantha no lloraba, no se quejaba. Sonreía.
Le dijo con una calma desconcertante:

(text-colour:#7a5c00)[Samantha:] —Estoy bien, mamá. Ahora soy como los demás.

Escuchar ese relato me heló la sangre.
Al entrar después a la sala de consultas, la encontré como siempre: sentada en el diván, mirando por la ventana. Al escuchar la puerta, se giró hacia mí. Durante un instante creí que vería el rostro inexpresivo de siempre. Pero no.
En su cara había una amplia sonrisa.

(text-colour:#7a5c00)[Samantha:] —Hola, doctor —me saludó antes de que pudiera decir palabra.

No sé cómo describirlo.
Algo dentro de Samantha había cambiado. Y lo cierto es que no sé si para bien.
</div>

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
