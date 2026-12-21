---
id: cap4/campo-dibujo-dado
capitulo: 4
estado: implementada
pasaje: Campo Dibujo Dado
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: []
escribe_estado: []
salidas: [Fuera de Blackwood, Valla Rota, Mirador, Lago, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Campo Dibujo Dado». Decisiones: D4-12; T-040, H-16 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha le da el dibujo; Cheshire lo abraza a escondidas y desde entonces la acompaña.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Cheshire coge el dibujo, lo mira un momento y se gira para que no la vea.
- Samantha, extrañada, se asoma y la ve abrazar el dibujo con los ojos cerrados (T-040).
- Cheshire vuelve a su tono de siempre y se queda con ella: la acompaña el resto del capítulo.
- Nada se explica (H-16).
- Termina con los caminos del campo.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar por qué le importa el dibujo o quién lo hizo.
- Que Cheshire llore o diga lo que siente.

## Tono
Un instante tierno, que Cheshire tapa enseguida.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Borrador de la IA con lo hablado (T-040, D4-12; regla «Huecos», T-182), corregido y aceptado por el autor (2026-12-20): suyos son el arranque («La mirada de Cheshire acaba convenciendo…», «como quien ha encontrado un tesoro») y la mano sobre el bolsillo; el resto es del borrador. La IA recuperó, con el visto bueno del autor, «se da la vuelta y le da la espalda» (hecho obligatorio).
Viene de la mirada de Cheshire al final de «Campo Cheshire». «Hay que seguir adelante»: como en «Inicio» y «Valla Rota». Los caminos del campo, al final, no van en el texto.
Texto plano: la implementación lo traduce a Harlowe. -->
La mirada de Cheshire acaba convenciendo a Samantha, que sonríe y le tiende el papel. Cheshire lo coge entre las manos como quien ha encontrado un tesoro. Lo mira un momento y, de pronto, se da la vuelta y le da la espalda.
Samantha, extrañada, da un paso a un lado y se asoma, despacio.
Cheshire tiene los ojos cerrados. Aprieta el dibujo contra el pecho, abrazado con los dos brazos, como si temiera que alguien fuera a quitárselo.
Samantha no se atreve a decir nada.
Al cabo de unos segundos, Cheshire abre los ojos, dobla la hoja con cuidado y la guarda, y deja un momento la mano sobre el bolsillo. Cuando se vuelve hacia Samantha, ya sonríe como siempre.

(text-colour:purple)[Cheshire: ] —Bueno, ¿a qué esperas? —canturrea, con un saltito—. Hay que seguir adelante.

Echa a andar a su lado. Esta vez no sale corriendo.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
La mirada de Cheshire acaba convenciendo a Samantha, que sonríe y le tiende el papel. Cheshire lo coge entre las manos como quien ha encontrado un tesoro. Lo mira un momento y, de pronto, se da la vuelta y le da la espalda.
Samantha, extrañada, da un paso a un lado y se asoma, despacio. La hierba cruje bajo sus pies.
Cheshire tiene los ojos cerrados. Aprieta el dibujo contra el pecho, abrazado con los dos brazos, como si temiera que alguien fuera a quitárselo.
Samantha no se atreve a decir nada. Solo se oye la respiración de Cheshire, lenta.
Al cabo de unos segundos, Cheshire abre los ojos, dobla la hoja con cuidado y la guarda, y deja un momento la mano sobre el bolsillo. Cuando se vuelve hacia Samantha, ya sonríe como siempre.

(text-colour:purple)[Cheshire: ] —Bueno, ¿a qué esperas? —canturrea, con un saltito—. Hay que seguir adelante.

Echa a andar a su lado. Esta vez no sale corriendo.
**Al final**
`_frag/cap4/caminos` con la tabla del campo.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «La hierba cruje bajo sus pies» (sonido).
- «Solo se oye la respiración de Cheshire, lenta» (sonido; sin decir lo que siente, como pide la ficha).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
