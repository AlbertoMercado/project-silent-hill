---
id: cap4/huida-cheshire
capitulo: 4
estado: implementada
pasaje: Huida Cheshire
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire, mujer]
lugares: [exterior]
lee_estado: []
escribe_estado: []
salidas: [Mansión]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Huida Cheshire». Decisiones: D4-26 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire arrastra a Samantha por toda la isla hasta la mansión.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Corren pasando por todas partes hasta la mansión.
- En la fachada, Cheshire grita: «¡No queda más remedio, nos refugiaremos allí!».
- Enlace → `Mansión`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar a la mujer o a Cheshire.

## Tono
Carrera sin aliento.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182) sobre el esquema (mensajes 7 y 8), aceptado por el autor (2026-12-20). Del autor, la carrera por todas partes y la frase final de Cheshire; de la IA, la redacción. No nombra lugares: vale empiece donde empiece el ataque. El enlace a `Mansión` no va en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
Corren sin mirar atrás. Cruzan la hierba, saltan entre los arbustos y suben la ladera a trompicones, con la niebla abriéndose a su paso. A su espalda, los gritos de la mujer se van quedando atrás, pero no se apagan. Cheshire no suelta la mano de Samantha ni un segundo. Cuando por fin aparece la mansión, con sus ventanas encendidas, Cheshire grita sin dejar de correr:

(text-colour:purple)[Cheshire: ] —¡No queda más remedio, nos refugiaremos allí!

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Corren sin mirar atrás. Cruzan la hierba, saltan entre los arbustos y suben la ladera a trompicones, con la niebla abriéndose a su paso. A su espalda, los gritos de la mujer se van quedando atrás, pero no se apagan. Cheshire no suelta la mano de Samantha ni un segundo; tiene los dedos helados y aprieta fuerte. Cuando por fin aparece la mansión, con sus ventanas encendidas, Cheshire grita sin dejar de correr:

(text-colour:purple)[Cheshire: ] —¡No queda más remedio, nos refugiaremos allí!

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «tiene los dedos helados y aprieta fuerte», la mano de Cheshire (tacto, temperatura; los guantes no tienen dedos, CHE-02).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
