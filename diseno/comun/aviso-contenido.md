---
id: comun/aviso-contenido
capitulo: aviso
estado: esqueleto
pasaje: Aviso de contenido
tipo: escena
personajes: []
lugares: []
lee_estado: [ninguno (`_frag/aviso/continuar` lee las etiquetas de los pasajes, no estado; el HUD no sale por `no-hud`)]
escribe_estado: [ninguno]
salidas: [_frag/aviso/continuar → pasaje del capítulo con la etiqueta inicio-capitulo]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-052, 2026-12-02). Pasaje: «Aviso de contenido», en shared/aviso/aviso.twee (lo escribe implementacion, T-053).
De docs/JUEGO.md §6: dónde vive, el nombre del pasaje, la etiqueta no-hud, que sale al empezar cada capítulo, que es el mismo texto en todos
y que termina con (display:"_frag/aviso/continuar"); el enlace «Continuar» y el error de montaje son de arquitectura (shared/logic/aviso.twee).
De T-039 (decidido por el autor, 2026-11-10 y 2026-11-27): los temas, el recurso de ayuda genérico, que no adelanta la Verdad y que el texto lo da y lo aprueba el autor.
De diseno/cap3/diseno.md, «Piezas comunes»: en el cap. 3, «Continuar» va a Recapitulación.
Canon que limita el texto: C5 y N8 (bible/control-calidad.md); M-06, M-07, M-11; JUS-05, SAM-15; bible/estilo.md (anglicismos, moraleja).
Formato: shared/style/base.css (.titulo y el margen del texto solo con escena-sin-titulo o escena-principal; T-073).
REABIERTA por diseno-capitulos (T-208, 2026-12-24): el cap. 5 trata temas sexuales, y el aviso, común a todos los capítulos, tiene que nombrarlos
(diseno/_borrador-cap5.md, apartado 4, punto 6, acordado con el autor). Vuelve a esqueleto: «Narración» y «Narración enriquecida» son todavía
el texto anterior (aprobado el 2026-12-13), el que hoy está en shared/aviso/aviso.twee; sirve de base y se cambia en T-211.
No hay texto base del autor (T-052): ningún deployment tiene aviso.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor; T-072). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Antes de empezar cada capítulo, avisar al jugador, fuera de la ficción, de los temas sensibles de la historia y darle un recurso de ayuda genérico, sin adelantar nada de la trama.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con el título «Aviso» con el formato de «FIN CAPÍTULO N»: `<span class="titulo">Aviso</span>` dentro del texto (decidido por el autor, T-052, DUDA-1).
- Dice que es una obra de ficción, sin ninguna relación con situaciones o personas reales, como en los avisos habituales de este tipo (decidido por el autor, T-052, DUDA-6 b). Es una frase del mundo real, fuera de la ficción: no dice ni da a entender nada sobre lo que es real dentro del juego (M-06, M-07).
- Nombra los temas de la historia: la autolesión, la muerte y la salud mental (T-039). «La muerte», sin más: no «de un adolescente» ni «de una persona joven», para no apuntar a JUS-05 (decidido por el autor, T-052, DUDA-7 c). Son temas de la obra; no se atribuyen a ningún personaje.
- Nombra también el **contenido sexual** (T-208; acordado con el autor, `diseno/_borrador-cap5.md`, apartado 4). Como tema de la historia, igual que los otros: sin decir en qué capítulo sale ni a quién afecta. En la obra se sugiere y no se describe.
- Da un recurso de ayuda **genérico**, sin números de teléfono ni organizaciones: por ejemplo, hablar con alguien de confianza o llamar a los servicios de emergencia de su país (T-039). Va en un párrafo aparte, al final, justo antes de «Continuar» (decidido por el autor, T-052, DUDA-3 b).
- Tutea al jugador, como las «Normas del juego» del cap. 1 (decidido por el autor, T-052, DUDA-5 a). Habla fuera de la ficción: EST-01 (presente, tercera persona focalizada en Samantha) no se aplica.
- Es el mismo texto para todos los capítulos y sale al empezar cada uno: no lee estado, no tiene variantes y no da por hecho cuál es el capítulo ni si el jugador ya lo vio (docs/JUEGO.md §6).
- La última línea es `(display:"_frag/aviso/continuar")` (docs/JUEGO.md §6; tools/test_aviso.py lo comprueba). El pasaje no tiene ningún otro enlace: el texto del enlace («Continuar»), su destino y la opción de no volver a mostrar el aviso (T-074) los pone el fragmento común, no este texto.
- Etiquetas: `no-hud` (docs/JUEGO.md §6) y `escena-sin-titulo`: sin ella `.titulo` no tiene formato y el texto ocupa todo el ancho, sin margen (shared/style/base.css; decidido por el autor, T-052, DUDA-2 a; T-073).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Ninguno de la ficción: ni ambientación, ni detalles sensoriales, ni lugares.

## Prohibido
- Adelantar la Verdad (C5, M-11, JUS-05, SAM-15): no nombrar a Justin, no decir quién muere, cómo ni por qué, no decir quién se autolesiona ni relacionar ningún tema con un personaje.
- Nombrar a Samantha, Cheshire, Hartmann, Marta o el hospital, o cualquier hecho de la trama.
- Revelar M-06 o darlo a entender: que el juego ocurre en su mente o que algo dentro del juego no es real.
- Números de teléfono, organizaciones o recursos de un país concreto (T-039).
- Etiquetas clínicas o diagnósticos («negación», «alucinación», nombres de trastornos…) (M-07). Los temas de T-039 no cuentan como etiqueta: los decidió el autor para el aviso.
- Detallar el método o los instrumentos (N8).
- Adelantar la historia de Valerie (VAL-06, VAL-08): nada de fotos, chantaje, doble vida, fiestas ni mazmorras. Tampoco presentar el sexo como algo malo o vergonzoso: es un tema más.
- Tono de spoiler o de reclamo («escalofriante», «perturbador», «no apto para…» como gancho): no se vende el contenido. Si el autor quiere una edad recomendada (DUDA-8), se da como dato, en una frase sobria.
- Anglicismos: «trigger warning», «TW», «spoiler»… (bible/estilo.md).
- Una moraleja, un sermón o un consejo de vida, más allá del recurso de ayuda (bible/estilo.md, N8).
- Nada propio de un capítulo: ni número, ni título de capítulo, ni «este capítulo…» (es el mismo texto para todos).
- Mencionar la opción de no volver a mostrar el aviso: la pinta el fragmento común (T-074).

## Tono
Sobrio, directo y cálido. Ni alarmista ni frío. Respeta al jugador: informa, no asusta ni vende.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna: es el mismo texto en todos los capítulos (docs/JUEGO.md §6).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->
<span class="titulo">Aviso</span>
Esta es una obra de ficción. Los personajes y los hechos que se narran no guardan relación con personas ni situaciones reales.

La historia trata temas que pueden resultar difíciles: la autolesión, la muerte y la salud mental. Juega a tu ritmo y haz una pausa siempre que lo necesites.

Si alguno de estos temas te toca de cerca y estás pasando un mal momento, no tienes por qué afrontarlo a solas: habla con alguien de confianza o, si estás en peligro, llama a los servicios de emergencia de tu país.

(display:"_frag/aviso/continuar")

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<span class="titulo">Aviso</span>
Esta es una obra de ficción. Los personajes y los hechos que se narran no guardan relación con personas ni situaciones reales.

La historia trata temas que pueden resultar difíciles: la autolesión, la muerte y la salud mental. Juega a tu ritmo y haz una pausa siempre que lo necesites.

Si alguno de estos temas te toca de cerca y estás pasando un mal momento, no tienes por qué afrontarlo a solas: habla con alguien de confianza o, si estás en peligro, llama a los servicios de emergencia de tu país.

(display:"_frag/aviso/continuar")

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno: el aviso habla fuera de la ficción y su ficha no admite detalles sensoriales, de ambientación ni de lugar.

## DUDAS
- **DUDA-8 · ¿Se recomienda una edad?** (T-208; la decide el autor.) Sería una recomendación suya, no una clasificación oficial (PEGI u otra), y el texto no debe parecerlo.
  - a) **A partir de 16 años** (recomendada): la autolesión y el sexo están, pero sugeridos, sin escenas explícitas.
  - b) A partir de 18 años: lo más prudente, aunque da a entender un contenido más explícito que el que hay.
  - c) Sin edad: solo se nombran los temas y decide cada uno.
- **DUDA-9 · ¿Cómo se nombra?** (T-208; la decide el autor.)
  - a) **«…la autolesión, la muerte, la salud mental y el contenido sexual, que se sugiere pero no se muestra»** (recomendada): informa mejor a quien duda si jugar.
  - b) «…la autolesión, la muerte, la salud mental y la sexualidad», sin más.

<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Resueltas: el autor decidió DUDA-1 (título «Aviso»), DUDA-2 (etiquetas), DUDA-3 (recurso aparte), DUDA-5 (tuteo), DUDA-6 (aviso de ficción) y DUDA-7 («la muerte», sin más) en T-052, y están en «Hechos obligatorios». DUDA-4 (opción de no volver a mostrar el aviso) es de arquitectura: T-074.
