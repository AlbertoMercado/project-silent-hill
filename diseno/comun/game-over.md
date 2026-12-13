---
id: comun/game-over
capitulo: comun
estado: implementada
pasaje: Game Over
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, hartmann]
lugares: [hab207]
lee_estado: [ninguno (el desvío de D-05 lee $estado's cordura, pero no actúa en `Game Over`; el HUD no sale por `no-hud`)]
escribe_estado: [ninguno (`(restart:)` recarga la página y no queda estado)]
salidas: [_frag/juego/reiniciar → (restart:) → primera pantalla del capítulo]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-050, 2026-12-02). Pasaje: «Game Over», en shared/comun/game_over.twee (lo escribe implementacion, T-051).
De docs/JUEGO.md: dónde vive, el nombre del pasaje, la etiqueta no-hud, cómo se llega (desvío de D-05) y el (display:"_frag/juego/reiniciar") del final; el reinicio no deja estado.
De diseno/cap3/diseno.md: D-04 (común a todo el juego) y D-05. Canon: M-10, M-05, M-06, M-07, EST-01, L207-01, HAR-04, HAR-09, SAM-09, SAM-10, MUJ-04, MUJ-05; N1 y N8 (bible/control-calidad.md); excepción GAME OVER (bible/estilo.md).
No hay texto base del autor: el .twee del cap. 3 no tiene Game Over.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor; T-070). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Final de la Samantha que se rinde: encerrada con camisa de fuerza en un rincón de su habitación, mientras Hartmann la mira por la mirilla, lo lamenta y se va.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es un **final** de la historia: no continúa ni da palabra clave (M-10). Se llega solo por el desvío, con cordura 0 (D-05, docs/JUEGO.md §2).
- Samantha está en un rincón de su habitación, con camisa de fuerza, la mirada perdida y el pelo desordenado. Tiene pequeños tics en la cara, como un parpadeo incontrolado (M-10). De su aspecto, solo esto: ni rasgos de la protagonista (SAM-01) ni de la Samantha real (SAM-09) (decidido por el autor, T-050, DUDA-2 c).
- Se describe la habitación según L207-01: ventana pequeña y alta con tres barrotes; puerta de metal gris con mirilla; baño lateral; escritorio metálico con silla; cama individual con el colchón hundido.
- El Dr. Samuel Hartmann la observa por la mirilla desde el pasillo, da un pequeño suspiro y se aleja diciendo «Lo siento, Sam…» (M-10, HAR-04). El diálogo va con el formato de estilo.md: `(text-colour:navy)[Dr. Hartmann:] —Lo siento, Sam…`
- Presente y narrador en tercera persona que ve la escena: puede contar a Samantha desde fuera y a Hartmann en el pasillo, aunque ella no lo vea; no entra en conflicto con EST-01 (decidido por el autor, T-050, DUDA-1). Sigue sin saber lo que piensa Hartmann: su pesar se muestra con el suspiro y la frase.
- Termina con el rótulo «GAME OVER» con el formato de «FIN CAPÍTULO N» de los caps. 1 y 2: `<span class="titulo">GAME OVER</span>` dentro del texto (M-10). Después del rótulo, como última línea, `(display:"_frag/juego/reiniciar")` (docs/JUEGO.md §2). El pasaje no tiene más enlaces.
- Etiquetas: `no-hud` (docs/JUEGO.md) y `escena-sin-titulo` (sin ella `.titulo` no tiene formato, `shared/style/base.css`; T-071).
- Una sola versión: es igual desde cualquier capítulo y no lee estado (D-04; decidido por el autor, T-050, DUDA-3 a).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Olores y sonidos del hospital ya en el canon (desinfectante, metal, humedad) y el sonido de los pasos que se alejan.

## Prohibido
- Decir o dar a entender explícitamente que es la mujer de la planta 3 o el reflejo del espejo (el AVISO de C5 solo acepta el parecido; SAM-09, MUJ-04, M-07).
- Explicar que todo ocurre en su mente o usar etiquetas clínicas («negación», «brote», «alucinación»…) (M-06, M-07).
- Regodearse en la camisa de fuerza o en los tics, o caricaturizar el trastorno: nada de gritos, babas ni «la loca del rincón» (N8, M-10).
- Hartmann como el doctor malvado del tópico: nada de sonrisa, frialdad satisfecha, notas clínicas ni castigo. Lo siente de verdad (N1, HAR-09).
- Revelar el contenido de HAR-09, SAM-15 o de cualquier fragmento de la Verdad: se puede llegar sin haber leído ninguno.
- Dar una palabra clave o un código, o prometer que sigue (M-10). El texto tampoco dice adónde vuelve el reinicio: eso lo hace el enlace común.
- Nada propio de un capítulo: Cheshire, Marta, objetos del inventario, el cuchillo, heridas concretas o lugares que no sean la habitación (D-04).
- Una moraleja final (estilo.md).

## Tono
Quietud y derrota, sin estridencia. Compasión contenida en Hartmann. Frases cortas al final, antes del rótulo.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna (D-04; DUDA-3 a).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->
En un rincón de la habitación, sentada en el suelo, con la espalda contra la pared, está Samantha. La camisa de fuerza le sujeta los brazos cruzados sobre el pecho. Tiene el pelo desordenado y la mirada perdida en algún punto de las baldosas. De vez en cuando, un parpadeo que no controla le cruza la cara.

En lo alto de la pared, la ventana pequeña con sus tres barrotes. Debajo, el escritorio metálico y su silla, la cama individual con el colchón hundido y, a un lado, la puerta del baño. Huele a desinfectante y a humedad.

Al otro lado de la puerta de metal gris, en el pasillo, el Dr. Samuel Hartmann mira por la mirilla. Se queda así un momento. Da un pequeño suspiro y se aparta de la puerta.

(text-colour:navy)[Dr. Hartmann:] —Lo siento, Sam…

Sus pasos se alejan por el pasillo hasta que dejan de oírse.

Samantha no se mueve.

<span class="titulo">GAME OVER</span>
(display:"_frag/juego/reiniciar")

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
En un rincón de la habitación, sentada en el suelo, con la espalda contra la pared fría, está Samantha. La camisa de fuerza le sujeta los brazos cruzados sobre el pecho; la tela, gruesa y áspera, apenas cede cuando respira. Tiene el pelo desordenado y la mirada perdida en algún punto de las baldosas. De vez en cuando, un parpadeo que no controla le cruza la cara.

En lo alto de la pared, la ventana pequeña con sus tres barrotes. Debajo, el escritorio metálico y su silla, la cama individual con el colchón hundido y, a un lado, la puerta del baño. Huele a desinfectante, a metal oxidado y a humedad.

Al otro lado de la puerta de metal gris, en el pasillo, el Dr. Samuel Hartmann mira por la mirilla. Se queda así un momento. Da un pequeño suspiro y se aparta de la puerta.

(text-colour:navy)[Dr. Hartmann:] —Lo siento, Sam…

Sus pasos se alejan por el pasillo, cada vez más débiles, hasta que dejan de oírse.

Samantha no se mueve.

<span class="titulo">GAME OVER</span>
(display:"_frag/juego/reiniciar")

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «con la espalda contra la pared fría» (temperatura; la pared del rincón, ya en la narración).
- «la tela, gruesa y áspera, apenas cede cuando respira» (tacto; la camisa de fuerza, ya en la narración). Sobrio, sin regodeo (N8).
- «a metal oxidado» (olor; L207-04: desinfectante, metal oxidado, humedad; la ficha permite metal).
- «cada vez más débiles» (sonido; los pasos que se alejan, permitido por la ficha).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna: DUDA-1 (punto de vista), DUDA-2 (aspecto) y DUDA-3 (variantes) las decidió el autor en T-050 y están en «Hechos obligatorios».
