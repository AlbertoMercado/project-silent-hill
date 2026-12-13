---
id: verdad/1/pagina/1
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/1/pagina/1
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, hartmann]
lugares: []
lee_estado: []
escribe_estado: []
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-049, 2026-12-02). Pasaje: «_frag/verdad/1/pagina/1», en shared/verdad/fragmento-1.twee (lo escribe implementacion, T-029).
De docs/VERDAD.md: dónde vive el texto, el nombre del pasaje y que el lector común (shared/logic/verdad.twee) pagina, decide «completo» y suma la Verdad: la página no lee ni escribe estado.
De diseno/cap3/diseno.md: D-15, D-18 y V-1…V-5. Canon: M-11, SAM-07, SAM-13, SAM-14, SAM-15, HAR-07, MAR-06; N8 (bible/control-calidad.md).
Lo que es del cap. 3 (Consulta Archivador, Expediente, Expediente Completo e Incompleto, Marta, cierre de la consulta) está en diseno/cap3/fichas/.
Siguiente paso: preparacion-pasaje («Narración»). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Hartmann recuerda su primera sesión con Samantha, a los 8 años: una niña inexpresiva que solo dice que le gustan los puzzles.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Base: «Página 1» del `.twee` de `Capitulo 3/deployment/` (D-18), sin cambiar nada salvo las erratas: «derivados a mi» → «derivados a mí» (T-029) y las que señale `tools/revisar_texto.py`.
- La primera vez que la vio, Samantha tenía ocho años (SAM-07, HAR-07).
- Los padres, derivados por el pediatra, hablan de una //“incapacidad para mostrar emociones”// y de su creciente aislamiento; temen no comprenderla ni saber ayudarla.
- Ella está sentada en el diván, mirando por la ventana, con una quietud poco común; al abrirse la puerta gira el rostro sin cambiar la expresión.
- Él se presenta: «Samuel, doctor Samuel Hartmann», y le pregunta si puede llamarla Sam.
- Ella no responde: lo observa sin incomodidad, timidez, confusión ni miedo. Las preguntas sencillas sobre sus gustos no tienen respuesta.
- A punto de terminar la sesión, ella dice «Me gustan los puzzles», sin emoción, y tras un silencio «Mamá siempre me regala puzzles».
- Conclusión de Hartmann: la niña expresa lo que puede, no lo que siente; su lenguaje emocional está fragmentado, como las piezas de un puzzle que aún debía armar.
- Forma de página del `.twee`, dentro de la propia página (decidido por el autor, T-049, DUDA-3 a): contenedor `<div class="pagina-libro">` con la cabecera `<div class="normas-juego"><h3>Página 1</h3></div>`. Es la forma del expediente; los fragmentos en diario tendrán la suya.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Ninguno nuevo. El texto es canon (D-18; M-11: el fragmento se escribe una sola vez y con una sola forma): solo se corrigen erratas. La «Narración enriquecida» es la «Narración» con las erratas corregidas, y AÑADIDOS: Ninguno.

## Prohibido
- Cambiar la voz de Hartmann (primera persona, en pasado: es su expediente; M-11), los hechos o su orden (D-18).
- Nada de otros fragmentos ni de la historia posterior (SAM-11, SAM-15 salvo los 8 años; Justin, Cheshire, las cuchillas del padre, el hospital actual).
- Diagnósticos o etiquetas clínicas (M-07). Las palabras de los padres entre comillas y en cursiva se quedan como cita.
- Enlaces o macros de estado: la navegación es del lector (`_frag/verdad/navegacion`) y el cierre, del capítulo.
- Adelantar lo de las páginas 2 y 3.

## Tono
Voz de un psiquiatra joven que recuerda con calidez y sobriedad; desconcierto contenido.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna. Forma fija (M-11): el mismo texto en cualquier capítulo que muestre el fragmento 1.

## Narración
<!-- Texto del autor (T-068): «Página 1» de `Capitulo 3/deployment/`, con su contenedor y su cabecera (DUDA-3 a de T-049), sin más cambios que las erratas de T-029: «derivados a mi» → «derivados a mí» (D-18, M-11). `revisar_texto.py` no señala otras. Aprobado por el autor (2026-12-10).
Texto plano: la implementación lo traduce a Harlowe. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>Página 1</h3></div>
La primera vez que vi a Samantha apenas tenía ocho años. Sus padres habían sido derivados a mí por su pediatra, preocupados por lo que describían como una //“incapacidad para mostrar emociones”// y su creciente aislamiento. Manifestaban miedo de no poder comprenderla ni saber cómo ayudar a su propia hija.
La encontré sentada en el diván de la sala de consultas, observando por la ventana con una quietud poco común para su edad. Al oír la puerta abrirse, giró el rostro hacia mí, aunque su expresión permaneció inmutable.
Me presenté de la forma más cálida posible:

(text-colour:navy)[Dr. Hartmann:] —Hola, Samantha. Me llamo Samuel, doctor Samuel Hartmann. ¿Puedo llamarte Sam?

No respondió. Me observaba en silencio, sin el menor rastro de incomodidad o de timidez. Ni confusión, ni miedo. Resultaba imposible determinar qué estaba pensando por su cabeza.
Formulé varias preguntas sencillas sobre sus gustos o actividades cotidianas, sin obtener reacción. Estuve a punto de dar por terminada la sesión cuando, de improviso, abrió la boca.

(text-colour:#7a5c00)[Samantha:] —Me gustan los puzzles —dijo.

Su voz no mostraba emoción alguna. No había entusiasmo, ni timidez, ni simple cortesía. Solo un dato objetivo, entregado con la neutralidad de una respuesta mecánica.
Añadió, tras un breve silencio:

(text-colour:#7a5c00)[Samantha:] —Mamá siempre me regala puzzles.

En ese momento supe que la niña expresaba lo que podía, no lo que sentía. Su lenguaje emocional estaba ahí, pero fragmentado… como las piezas de un puzzle que aún debía armar.
</div>

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<div class="pagina-libro">
<div class="normas-juego"><h3>Página 1</h3></div>
La primera vez que vi a Samantha apenas tenía ocho años. Sus padres habían sido derivados a mí por su pediatra, preocupados por lo que describían como una //“incapacidad para mostrar emociones”// y su creciente aislamiento. Manifestaban miedo de no poder comprenderla ni saber cómo ayudar a su propia hija.
La encontré sentada en el diván de la sala de consultas, observando por la ventana con una quietud poco común para su edad. Al oír la puerta abrirse, giró el rostro hacia mí, aunque su expresión permaneció inmutable.
Me presenté de la forma más cálida posible:

(text-colour:navy)[Dr. Hartmann:] —Hola, Samantha. Me llamo Samuel, doctor Samuel Hartmann. ¿Puedo llamarte Sam?

No respondió. Me observaba en silencio, sin el menor rastro de incomodidad o de timidez. Ni confusión, ni miedo. Resultaba imposible determinar qué estaba pensando por su cabeza.
Formulé varias preguntas sencillas sobre sus gustos o actividades cotidianas, sin obtener reacción. Estuve a punto de dar por terminada la sesión cuando, de improviso, abrió la boca.

(text-colour:#7a5c00)[Samantha:] —Me gustan los puzzles —dijo.

Su voz no mostraba emoción alguna. No había entusiasmo, ni timidez, ni simple cortesía. Solo un dato objetivo, entregado con la neutralidad de una respuesta mecánica.
Añadió, tras un breve silencio:

(text-colour:#7a5c00)[Samantha:] —Mamá siempre me regala puzzles.

En ese momento supe que la niña expresaba lo que podía, no lo que sentía. Su lenguaje emocional estaba ahí, pero fragmentado… como las piezas de un puzzle que aún debía armar.
</div>

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
