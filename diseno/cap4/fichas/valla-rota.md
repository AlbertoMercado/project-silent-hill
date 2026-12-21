---
id: cap4/valla-rota
capitulo: 4
estado: implementada
pasaje: Valla Rota
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (cheshire, valla, dibujo, lugares, fase), inventario]
escribe_estado: [c4's cheshire, c4's valla, afinidad −5 (guarda); en el enlace: inventario y c4's dibujo]
salidas: [Campo Abierto, Fuera de Blackwood, Valla Dibujo, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Valla Rota». Decisiones: D4-10, D4-11 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La valla rota por la que se sale del patio; puede estar Cheshire, o el dibujo caído.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Cheshire en la valla** (`cheshire` en_valla, guarda de primera vez): se sorprende, pregunta por dónde ha salido, con cara de fastidio dice que lo importante es que esté fuera y se va corriendo, «hay que seguir adelante». Afinidad **−5**; `cheshire` adelante, `valla` llegada.
- **El dibujo:** si `dibujo` es en_valla, Cheshire no está y (`valla` es sin_encuentro o ya la vio buscando en el campo), Samantha ve un papel en la hierba, junto al hueco: enlace «Recoger el papel» → `Valla Dibujo` (inventario «Dibujo», `dibujo` encontrado, en el enlace).
- No se explica cómo llegó el dibujo (D4-11).
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que Cheshire diga qué ha perdido.

## Tono
Tenso con Cheshire; neutro sola.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Tres casos: Cheshire en la valla (`cheshire` en_valla), el dibujo (condición de «Hechos») o sin nada. Un solo texto por caso para la primera visita y las repetidas, y para quien salió por la puerta o por el patio (nada de «volver sobre sus pasos»). Con Cheshire acompañando, sin frase propia (autor, 2026-12-18). **En la persecución, solo una línea de ubicación** (caso «Persecución» de «Narración»), `_frag/cap4/llegada` y los caminos (autor, 2026-12-18 y 2026-12-20; D4-27).

## Narración
<!-- Texto del autor (2026-12-18), pulido con él en preparacion-pasaje: ortografía, formato de diálogo, texto neutro para quien llega por primera vez (salió por la puerta), el papel «en la hierba, junto al hueco» (los arbustos están del lado del patio, HOS-04) y, aceptada por el autor, la frase de las luces de la mansión (D4-09) al final de cada caso. «Encontré una llave»: cap. 3, `Salida Puerta`.
Va después de `_frag/cap4/llegada`; el enlace «Recoger el papel», los caminos y la charla, al final, no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Caso 1. Cheshire espera en la valla (estado `en_valla`)**
Samantha recorre el pequeño sendero, con el muro a su lado. Puede ver el punto en que el muro se convierte en una valla, rodeada de arbustos por el lado del patio. Conforme se acerca, distingue una figura agachada junto al hueco. Es Cheshire. Se asoma hacia dentro desde fuera, como si quisiera comprobar algo.
Antes de que Samantha pueda llamar su atención, Cheshire pega un salto hacia atrás y gira la cabeza, con una mano en alto, en guardia. Al ver a Samantha parpadea varias veces y relaja el gesto, pero mira a la valla y a Samantha, una y otra vez, como si buscara alguna explicación. Al final se pone en pie, se sacude el polvo de las rodillas y se acerca a ella.

(text-colour:purple)[Cheshire: ] —¿Por dónde has salido? —pregunta, con un tono que deja ver algo de reproche.
(text-colour:yellow)[Samantha:] —Por la puerta principal… Encontré una llave…
(text-colour:purple)[Cheshire: ] —Ah…

Cheshire se aleja de Samantha con la cabeza gacha.

(text-colour:yellow)[Samantha:] —¿Te has enfadado?

Cheshire suelta un pequeño bufido, se cruza de brazos y aparta la cara, claramente indignada.

(text-colour:purple)[Cheshire: ] —¿Yo? Ja. ¿Por qué iba a enfadarme?

Samantha no puede evitar sonreír al verla así.

(text-colour:purple)[Cheshire: ] —Lo importante es que estás fuera, supongo… —dice, recuperando su actitud jovial y enérgica de siempre—. Ahora solo tenemos que seguir adelante.

Cheshire coge aire y echa a correr. Samantha levanta el brazo un segundo para detenerla, pero la chica ya se ha perdido entre los árboles. En lo alto de la colina, las luces brillan entre la niebla.
**Caso 2. El dibujo caído (condición de «Hechos obligatorios», D4-11)**
Samantha sigue los altos muros del hospital hasta que se convierten en una valla, rodeada de arbustos por el lado del patio, y llega hasta el pequeño hueco. En la hierba, junto al hueco, un pequeño trozo de papel llama su atención. En lo alto de la colina, las luces brillan entre la niebla.
**Caso 3. Sin nada**
Samantha sigue los altos muros del hospital hasta que se convierten en una valla, rodeada de arbustos por el lado del patio, y llega hasta el pequeño hueco. No hay nada que hacer aquí, piensa, y niega con la cabeza ante la idea de cruzar ese hueco y volver al hospital. En lo alto de la colina, las luces brillan entre la niebla.
**Persecución (solo esto; propuesta de la IA aceptada por el autor, 2026-12-20)**
La valla rota, junto a los muros del hospital.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar**
`_frag/cap4/llegada`.
**Caso 1. Cheshire espera en la valla (estado `en_valla`)**
Samantha recorre el pequeño sendero, con el muro a su lado, húmedo y frío cuando lo roza con los dedos. Puede ver el punto en que el muro se convierte en una valla, rodeada de arbustos por el lado del patio. Conforme se acerca, distingue una figura agachada junto al hueco. Es Cheshire. Se asoma hacia dentro desde fuera, como si quisiera comprobar algo.
Antes de que Samantha pueda llamar su atención, Cheshire pega un salto hacia atrás, que hace crujir las ramas, y gira la cabeza, con una mano en alto, en guardia. Al ver a Samantha parpadea varias veces y relaja el gesto, pero mira a la valla y a Samantha, una y otra vez, como si buscara alguna explicación. Al final se pone en pie, se sacude el polvo de las rodillas y se acerca a ella.

(text-colour:purple)[Cheshire: ] —¿Por dónde has salido? —pregunta, con un tono que deja ver algo de reproche.
(text-colour:yellow)[Samantha:] —Por la puerta principal… Encontré una llave…
(text-colour:purple)[Cheshire: ] —Ah…

Cheshire se aleja de Samantha con la cabeza gacha.

(text-colour:yellow)[Samantha:] —¿Te has enfadado?

Cheshire suelta un pequeño bufido, se cruza de brazos y aparta la cara, claramente indignada.

(text-colour:purple)[Cheshire: ] —¿Yo? Ja. ¿Por qué iba a enfadarme?

Samantha no puede evitar sonreír al verla así.

(text-colour:purple)[Cheshire: ] —Lo importante es que estás fuera, supongo… —dice, recuperando su actitud jovial y enérgica de siempre—. Ahora solo tenemos que seguir adelante.

Cheshire coge aire y echa a correr. Samantha levanta el brazo un segundo para detenerla, pero la chica ya se ha perdido entre los árboles. En lo alto de la colina, las luces brillan entre la niebla.
**Caso 2. El dibujo caído (condición de «Hechos obligatorios», D4-11)**
Samantha sigue los altos muros del hospital hasta que se convierten en una valla, rodeada de arbustos por el lado del patio, y llega hasta el pequeño hueco. En la hierba, junto al hueco, un pequeño trozo de papel doblado llama su atención. En lo alto de la colina, las luces brillan entre la niebla.
**Caso 3. Sin nada**
Samantha sigue los altos muros del hospital hasta que se convierten en una valla, rodeada de arbustos por el lado del patio, y llega hasta el pequeño hueco. Los alambres sueltos tintinean con la brisa. No hay nada que hacer aquí, piensa, y niega con la cabeza ante la idea de cruzar ese hueco y volver al hospital. En lo alto de la colina, las luces brillan entre la niebla.
**Persecución (solo esto)**
La valla rota, junto a los muros del hospital.
**Enlaces**
- «Recoger el papel»: solo en el caso 2; lleva a `Valla Dibujo`.
**Al final**
`_frag/cap4/caminos` y `_frag/cap4/charla`.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «húmedo y frío cuando lo roza con los dedos», el muro (tacto, temperatura; humedad, detalle permitido).
- «que hace crujir las ramas», en el salto de Cheshire (sonido; los arbustos del hueco, HOS-04).
- «doblado», en el papel del caso 2 (vista; como lo recoge `Valla Dibujo`).
- «Los alambres sueltos tintinean con la brisa» (sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
