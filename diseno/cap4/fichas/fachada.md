---
id: cap4/fachada
capitulo: 4
estado: implementada
pasaje: Fachada
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (cheshire, fase, pasos, lugares)]
escribe_estado: [en los enlaces: c4 (fase, sombra, cheshire) con _frag/cap4/mover]
salidas: [Mansión, Mirador, Lago, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Fachada». Decisiones: D4-21, D4-24, D4-25 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha llega a la mansión, en lo alto, la única salida, y duda si entrar.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Sola:** se queda pensativa, sin terminar de convencerse de que sea buena idea entrar.
- **Con Cheshire:** Samantha duda («¿No se supone que buscamos una salida?»); Cheshire responde que volver atrás no lo recomienda, que esto al menos es avanzar, y camina hacia la puerta (texto del autor, 2026-12-20).
- Enlace «Entrar en la mansión» → `Mansión`, siempre (también en la cuenta).
- Los caminos de vuelta: el primero que se coge pone en marcha la cuenta (D4-21). Si Cheshire seguía buscando en el campo, se va (autor, 2026-12-21): lo hace `_frag/cap4/mover`, sin texto aquí.
- En la cuenta: el indicio del paso (llegar aquí nunca dispara el ataque, D4-25).
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Explicar qué es la mansión.

## Tono
Umbral.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Primera llegada: sola o con Cheshire. Al volver (siempre en la cuenta, D4-21): una línea; el indicio lo da `_frag/cap4/llegada`. **En la persecución, una línea de ubicación** y solo el enlace de entrar (autor, 2026-12-20; D4-27).

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182) sobre el esquema (mensaje 1), con los diálogos que añadió el autor (2026-12-20) y aceptado por él. Del autor: los dos diálogos, la duda sola y «No hay vuelta atrás» en la persecución; de la IA: la descripción de la mansión (solo lo del canon: en lo alto, luces, extraña; EXT-05, EXT-07; nada de su interior, que es del cap. 5) y la línea al volver. «Donde duerme ese peñazo de doctor»: conjetura burlona de Cheshire, no explica la mansión (decidido por el autor).
Va después de `_frag/cap4/llegada`; el enlace «Entrar en la mansión», los caminos y la charla no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Primera llegada**
El sendero termina en lo más alto de la isla, frente a la mansión. Es enorme y oscura, y hay luz en muchas de sus ventanas, como si dentro hubiera alguien despierto. La niebla se arremolina en los escalones que suben hasta la puerta.
**Sola:**

(text-colour:yellow)[Samantha:] —¿Una mansión? No es lo que estoy buscando… Solo quiero salir de aquí…

Samantha se queda mirándola un buen rato. Es la única salida que ha encontrado, pero algo en ella le encoge el estómago. No termina de convencerse de que entrar sea buena idea.
**Con Cheshire:**

(text-colour:yellow)[Samantha:] —¿Una mansión? ¿Qué pinta aquí una mansión?
(text-colour:purple)[Cheshire: ] —Tal vez sea donde duerme ese peñazo de doctor, con los demás enfermeros.

Cheshire echa a andar hacia la puerta.

(text-colour:yellow)[Samantha:] —Espera. ¿No se supone que buscamos una salida?
(text-colour:purple)[Cheshire: ] —¿Y qué quieres hacer? —pregunta, mirándola por encima del hombro—. ¿Volver atrás? No te lo recomiendo… Esto, al menos, es avanzar.

**Al volver (en la cuenta)**
La mansión sigue allí, con sus ventanas encendidas, esperando.
**Persecución (solo esto)**
La mansión. La puerta está ahí mismo. No hay vuelta atrás.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar**
`_frag/cap4/llegada`.
**Primera llegada**
El sendero termina en lo más alto de la isla, frente a la mansión. Es enorme y oscura, y hay luz en muchas de sus ventanas, como si dentro hubiera alguien despierto. La niebla se arremolina en los escalones de piedra que suben hasta la puerta. Desde dentro no llega ningún ruido.
**Sola:**

(text-colour:yellow)[Samantha:] —¿Una mansión? No es lo que estoy buscando… Solo quiero salir de aquí…

Samantha se queda mirándola un buen rato. Es la única salida que ha encontrado, pero algo en ella le encoge el estómago. No termina de convencerse de que entrar sea buena idea.
**Con Cheshire:**

(text-colour:yellow)[Samantha:] —¿Una mansión? ¿Qué pinta aquí una mansión?
(text-colour:purple)[Cheshire: ] —Tal vez sea donde duerme ese peñazo de doctor, con los demás enfermeros.

Cheshire echa a andar hacia la puerta.

(text-colour:yellow)[Samantha:] —Espera. ¿No se supone que buscamos una salida?
(text-colour:purple)[Cheshire: ] —¿Y qué quieres hacer? —pregunta, mirándola por encima del hombro—. ¿Volver atrás? No te lo recomiendo… Esto, al menos, es avanzar.

**Al volver (en la cuenta)**
La mansión sigue allí, con sus ventanas encendidas, esperando.
**Persecución (solo esto)**
La mansión. La puerta está ahí mismo. No hay vuelta atrás.
**Al final**
`_frag/cap4/caminos` y `_frag/cap4/charla`.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «de piedra», los escalones (vista; no describe el interior, que es del cap. 5).
- «Desde dentro no llega ningún ruido» (sonido; no explica la mansión).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
