---
id: cap3/patio/levantarse
capitulo: 3
estado: implementada
pasaje: Patio Levantarse
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, derek]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/patio/cheshire]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Patio Levantarse». Decisiones: D-43; DER-01 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha ayuda al chico a levantarse; él le da las gracias y sigue corriendo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- El chico le da las gracias y sigue corriendo sin más (DER-01).
- Sigue a `Patio Cheshire`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)

## Tono
Breve, casi normal.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Borrador desde el esquema y DER-01 (T-060): el .twee no tiene texto. Aprobado por el autor tal cual (2026-12-09).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha le tiende la mano.
El chico la mira un instante, como si no entendiera de dónde ha salido. Luego se agarra a ella. Tiene la palma caliente, húmeda y áspera por el cemento.
Samantha tira con fuerza y él se pone en pie con un gruñido, tambaleándose. Se sacude las rodillas y se seca la frente con el antebrazo.

(text-colour:green)[Deportista:] —Gracias —dice, todavía sin aliento.

Por un momento, parece que va a añadir algo más. Pero solo asiente, se da la vuelta y echa a correr de nuevo, pegado a los muros, como si nada hubiera pasado.
Samantha se queda mirándolo, con la mano aún extendida. Es lo más normal que le ha pasado desde que despertó, y aun así le deja una sensación extraña.
Desde los arbustos, Cheshire sigue haciéndole señas.
**Enlace**
- «Ir con Cheshire»: va a `Patio Cheshire` (la afinidad −10 de ayudar ya se aplicó en el enlace de `Patio`).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha le tiende la mano.
El chico la mira un instante, como si no entendiera de dónde ha salido. Luego se agarra a ella. Tiene la palma caliente, húmeda y áspera por el cemento.
Samantha tira con fuerza y él se pone en pie con un gruñido, tambaleándose. Se sacude las rodillas y se seca la frente con el antebrazo.

(text-colour:green)[Deportista:] —Gracias —dice, todavía sin aliento.

Por un momento, parece que va a añadir algo más. Pero solo asiente, se da la vuelta y echa a correr de nuevo, pegado a los muros, como si nada hubiera pasado. Sus pasos golpean el cemento, cada vez más lejos.
Samantha se queda mirándolo, con la mano aún extendida. Es lo más normal que le ha pasado desde que despertó, y aun así le deja una sensación extraña.
Desde los arbustos, Cheshire sigue haciéndole señas.
**Enlace**
- «Ir con Cheshire»: va a `Patio Cheshire` (la afinidad −10 de ayudar ya se aplicó en el enlace de `Patio`).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Sus pasos golpean el cemento, cada vez más lejos» (sonido).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
