---
id: cap4/mansion
capitulo: 4
estado: implementada
pasaje: Mansión
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (cheshire, sombra)]
escribe_estado: []
salidas: [Epílogo]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Mansión». Decisiones: D4-34 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha cruza la puerta de la mansión.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La entrada, según cómo llega: **sola** (tras dudar ante la fachada), **con Cheshire** (que va delante hacia la puerta), **tras la huida con Cheshire** (sin aliento, Cheshire tirando de ella) o **tras la persecución** (sola, huyendo de la mujer).
- Una o dos frases al cruzar el umbral: la puerta, el interior en penumbra, el silencio de fuera.
- Enlace → `Epílogo`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Describir el interior de la mansión más allá del umbral (es el cap. 5).
- Explicar qué es la mansión.
- Números de cordura o de afinidad en el texto (D-27).

## Tono
Umbral; alivio inquieto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`c4's sombra` (persecucion o no) y `c4's cheshire` (acompana o no).

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182) sobre el diseño (D4-21, D4-26) y la fachada, aceptado por el autor (2026-12-20). Solo el umbral: penumbra y silencio; el interior es del cap. 5. «¿Vienes o no?», de la IA.
El enlace a `Epílogo` no va en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Sola, tras dudar en la fachada:**
Samantha respira hondo, sube los escalones y empuja la puerta. Cede con un quejido largo. Dentro, todo está en penumbra. Cruza el umbral y, a su espalda, el silencio de fuera se cierra como una cortina.
**Con Cheshire (estado `acompana`, sin ataque):**
Cheshire ya la espera en lo alto de los escalones, con la mano en el pomo.

(text-colour:purple)[Cheshire: ] —¿Vienes o no?

Empuja la puerta, que cede con un quejido largo, y se cuela dentro. Samantha la sigue. Dentro, todo está en penumbra. A su espalda, el silencio de fuera se cierra como una cortina.
**Tras la huida con Cheshire (después del ataque):**
Cheshire sube los escalones de dos en dos sin soltarla, empuja la puerta con el hombro y las dos caen dentro, sin aliento. La puerta se cierra tras ellas con un golpe sordo. Dentro, todo está en penumbra. Fuera, los gritos se apagan de golpe.
**Tras la persecución (`sombra` persecucion):**
Samantha sube los escalones a trompicones y se lanza contra la puerta con todo el cuerpo. Cede. Entra, la cierra a su espalda y se apoya en ella para no caer. Dentro, todo está en penumbra. Fuera, de pronto, solo hay silencio.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Sola, tras dudar en la fachada:**
Samantha respira hondo, sube los escalones y empuja la puerta. La madera está fría bajo su mano. Cede con un quejido largo. Dentro, todo está en penumbra. Cruza el umbral y, a su espalda, el silencio de fuera se cierra como una cortina.
**Con Cheshire (estado `acompana`, sin ataque):**
Cheshire ya la espera en lo alto de los escalones, con la mano en el pomo.

(text-colour:purple)[Cheshire: ] —¿Vienes o no?

Empuja la puerta, que cede con un quejido largo, y se cuela dentro. Samantha la sigue. Dentro, todo está en penumbra. A su espalda, el silencio de fuera se cierra como una cortina.
**Tras la huida con Cheshire (después del ataque):**
Cheshire sube los escalones de dos en dos sin soltarla, empuja la puerta con el hombro y las dos caen dentro, sin aliento. La puerta se cierra tras ellas con un golpe sordo. Dentro, todo está en penumbra. Fuera, los gritos se apagan de golpe.
**Tras la persecución (`sombra` persecucion):**
Samantha sube los escalones a trompicones y se lanza contra la puerta con todo el cuerpo. Cede. Entra, la cierra a su espalda y se apoya en ella para no caer, jadeando. Dentro, todo está en penumbra. Fuera, de pronto, solo hay silencio.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «La madera está fría bajo su mano», la puerta (tacto, temperatura; solo el umbral).
- «jadeando», tras la persecución (sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
