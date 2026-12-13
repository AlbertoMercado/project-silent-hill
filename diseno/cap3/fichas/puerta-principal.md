---
id: cap3/puerta-principal
capitulo: 3
estado: implementada
pasaje: Puerta Principal
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3's puerta]
escribe_estado: [$estado's cap3's puerta (guarda)]
salidas: [cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Puerta Principal». Decisiones: D-28, D-37 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha intenta salir por la puerta principal y la encuentra cerrada.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La puerta principal está cerrada; Samantha se frustra y maldice (esquema).
- La primera vez ve un destello al otro lado de la recepción, que está vacía: solo el destello detrás del mostrador (HOS-09, D-28). Eso desbloquea «Asomarse a la recepción».
- La primera visita se marca con guarda (D-34).
- Vuelve al hall (D-06). El enlace dice «Alejarse de la puerta», no «Volver al hall»: Samantha ya está en el hall (decidido por el autor, T-060).
- La primera vez, Samantha maldice con «—¡Maldita sea!» tras golpear la puerta, y al mirar alrededor ve que la recepción está vacía (decidido por el autor, T-060).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Puerta Principal» del `.twee`.

## Prohibido
- «Las enfermeras en recepción hojeaban papeles» del `.twee`: la recepción está vacía (D-28).
- Decir que el destello es una llave: lo descubre en la recepción.

## Tono
Frustración.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Segunda visita y siguientes (sin la llave): la sigue encontrando cerrada; suspira y tira del picaporte, inútil (esquema). Texto: borrador aprobado por el autor, T-060; sin nombrar el destello ni la llave, y con «pomo» como en la primera visita.

## Narración
<!-- Texto del autor (T-060): primera visita, base del .twee en presente, sin las enfermeras (D-28); vueltas, borrador aprobado tal cual por el autor. La guarda de `puerta` la fija implementacion (D-34, regla 4). -->
(if: $estado's cap3's puerta is "sin_visitar")[
El vestíbulo parece contener la respiración con ella. Samantha se acerca despacio a la puerta principal; cada paso resuena con un eco metálico en el suelo pulido. Su pecho se agita con la expectativa.
Se detiene frente al portón doble de madera y cristal, tan imponente como las rejas de una prisión. Alza la mano hacia el pomo. Duda. Mira a su alrededor: la recepción está vacía. Nadie parece prestarle atención.
Traga saliva.
Sus dedos temblorosos se cierran sobre el pomo frío. Gira con fuerza.

Clac.

El sonido de un cerrojo basta para helarle la sangre. Tira con rabia, golpea la puerta con la palma. Nada.

(text-colour:yellow)[Samantha:] —¡Maldita sea!

Frustrada, se deja caer contra la madera, apoyando la espalda y la cabeza. Cierra los ojos. El murmullo lejano de voces, el zumbido de las luces, todo se desdibuja.
Entonces algo distinto llama su atención.
Un destello.
Samantha abre los ojos y gira la cabeza. Desde detrás del mostrador de recepción, entre el desorden de carpetas y archivadores, un brillo diminuto la reclama. No es un reflejo casual: parpadea, insistente, como si la llamara.
Su respiración se acelera.

(text-colour:yellow)[Samantha:] —¿Qué es eso…?

El plan de salir por la puerta principal ha fallado… pero tal vez aquel destello esconda la clave.
]
(else:)[
Sus pasos la llevan otra vez hasta el portón doble, casi sin pensarlo, como si el cuerpo se negara a aceptar lo que la cabeza ya sabe. La madera y el cristal siguen ahí, inmóviles, indiferentes a su urgencia.
Apoya la mano en el pomo. El metal está tan frío como la primera vez. Lo gira. Tira una vez, y otra. El cerrojo responde con el mismo chasquido seco, una negativa que ya conoce de memoria.

Clac.

Samantha apoya la frente contra la madera y suelta un pequeño suspiro, apenas un hilo de aire. Aun así, sus dedos vuelven a cerrarse sobre el pomo y tiran una última vez, sin fuerza, como quien llama a una puerta sabiendo que nadie va a abrir.
A su espalda, el hall le devuelve el eco de su propio suspiro.
]

[[Alejarse de la puerta->Hall]]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if: $estado's cap3's puerta is "sin_visitar")[
El vestíbulo parece contener la respiración con ella. Samantha se acerca despacio a la puerta principal; cada paso resuena con un eco metálico en el suelo pulido. Su pecho se agita con la expectativa.
Se detiene frente al portón doble de madera y cristal, tan imponente como las rejas de una prisión. Alza la mano hacia el pomo. Duda. Mira a su alrededor: la recepción está vacía. Nadie parece prestarle atención.
Traga saliva.
Sus dedos temblorosos se cierran sobre el pomo frío. Gira con fuerza.

Clac.

El sonido de un cerrojo basta para helarle la sangre. Tira con rabia, golpea la puerta con la palma. La madera responde con un golpe sordo y un escozor que le sube por la mano. Nada.

(text-colour:yellow)[Samantha:] —¡Maldita sea!

Frustrada, se deja caer contra la madera, apoyando la espalda y la cabeza. Nota el frío en la nuca. Cierra los ojos. El murmullo lejano de voces, el zumbido de las luces, todo se desdibuja.
Entonces algo distinto llama su atención.
Un destello.
Samantha abre los ojos y gira la cabeza. Desde detrás del mostrador de recepción, entre el desorden de carpetas y archivadores, un brillo diminuto la reclama. No es un reflejo casual: parpadea, insistente, como si la llamara.
Su respiración se acelera.

(text-colour:yellow)[Samantha:] —¿Qué es eso…?

El plan de salir por la puerta principal ha fallado… pero tal vez aquel destello esconda la clave.
]
(else:)[
Sus pasos la llevan otra vez hasta el portón doble, casi sin pensarlo, como si el cuerpo se negara a aceptar lo que la cabeza ya sabe. La madera y el cristal siguen ahí, inmóviles, indiferentes a su urgencia. Huele a cera y a barniz viejo.
Apoya la mano en el pomo. El metal está tan frío como la primera vez. Lo gira. Tira una vez, y otra. El cerrojo responde con el mismo chasquido seco, una negativa que ya conoce de memoria.

Clac.

Samantha apoya la frente contra la madera y suelta un pequeño suspiro, apenas un hilo de aire. Aun así, sus dedos vuelven a cerrarse sobre el pomo y tiran una última vez, sin fuerza, como quien llama a una puerta sabiendo que nadie va a abrir.
A su espalda, el hall le devuelve el eco de su propio suspiro.
]

[[Alejarse de la puerta->Hall]]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Primera visita: «La madera responde con un golpe sordo y un escozor que le sube por la mano» (sonido y tacto, tras el golpe con la palma).
- Primera visita: «Nota el frío en la nuca» (temperatura).
- Vueltas: «Huele a cera y a barniz viejo» (olor; la cera sale del «suelo encerado» de `hall-hartmann`).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
