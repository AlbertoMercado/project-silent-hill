---
id: cap4/campo-dibujo-negado
capitulo: 4
estado: implementada
pasaje: Campo Dibujo Negado
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: []
escribe_estado: []
salidas: [Fuera de Blackwood, Valla Rota, Mirador, Lago, Ataque]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Campo Dibujo Negado». Decisiones: D4-12, D4-13 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se niega a darle el dibujo y Cheshire se va furiosa.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Cheshire se va furiosa, con algo como «apáñatelas por tu cuenta, a ver cómo te va…» (borrador).
- No vuelve en el capítulo. El dibujo sigue en el inventario.
- Termina con los caminos del campo.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Que Cheshire explique por qué lo quería.

## Tono
Ruptura.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (2026-12-20), sobre un borrador de la IA con lo hablado (D4-12; regla «Huecos», T-182), pulido con él: ortografía y formato de diálogo; «en la niebla» por «entre los árboles» (el campo no tiene árboles, `campo-abierto`) y «apáñatelas por tu cuenta», como en el esquema. «Es mío» no explica por qué lo quiere (Prohibido).
Viene de la mirada de Cheshire al final de «Campo Cheshire». Los caminos del campo, al final, no van en el texto.
Texto plano: la implementación lo traduce a Harlowe. -->
Pese a esa mirada, Samantha gira el cuerpo y encoge los brazos para alejar el papel de Cheshire. El gesto la desconcierta, y su expresión se convierte enseguida en rabia.

(text-colour:purple)[Cheshire: ] —¿Qué estás haciendo? —pregunta, gesticulando con las manos, exigente—. ¡Dámelo!
(text-colour:yellow)[Samantha:] —¿Por qué es tan importante?
(text-colour:purple)[Cheshire: ] —¿Y eso qué más da? —dice, cada vez más enfadada—. ¿De qué te sirve a ti? Es mío. ¡Dámelo!
(text-colour:yellow)[Samantha:] —Soy yo quien lo ha encontrado…

Samantha dobla el dibujo con cuidado y se lo guarda. Cheshire se enfurece por completo: baja los brazos y aprieta los puños.

(text-colour:purple)[Cheshire: ] —Muy bien, pues como tú quieras. Si vas a ir a tu bola, a partir de ahora apáñatelas por tu cuenta.

Cheshire se aleja, pero antes de perderse en la niebla se gira una última vez.

(text-colour:purple)[Cheshire: ] —A ver qué tal te va…

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Pese a esa mirada, Samantha gira el cuerpo y encoge los brazos para alejar el papel de Cheshire. El gesto la desconcierta, y su expresión se convierte enseguida en rabia.

(text-colour:purple)[Cheshire: ] —¿Qué estás haciendo? —pregunta, gesticulando con las manos, exigente—. ¡Dámelo!
(text-colour:yellow)[Samantha:] —¿Por qué es tan importante?
(text-colour:purple)[Cheshire: ] —¿Y eso qué más da? —dice, cada vez más enfadada—. ¿De qué te sirve a ti? Es mío. ¡Dámelo!
(text-colour:yellow)[Samantha:] —Soy yo quien lo ha encontrado…

Samantha dobla el dibujo con cuidado y se lo guarda. El papel cruje al doblarse. Cheshire se enfurece por completo: baja los brazos y aprieta los puños.

(text-colour:purple)[Cheshire: ] —Muy bien, pues como tú quieras. Si vas a ir a tu bola, a partir de ahora apáñatelas por tu cuenta.

Cheshire se aleja a grandes zancadas, pisando la hierba con rabia, pero antes de perderse en la niebla se gira una última vez.

(text-colour:purple)[Cheshire: ] —A ver qué tal te va…

**Al final**
`_frag/cap4/caminos` con la tabla del campo.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «El papel cruje al doblarse» (sonido).
- «a grandes zancadas, pisando la hierba con rabia», al irse Cheshire (movimiento, sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
