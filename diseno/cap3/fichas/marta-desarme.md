---
id: cap3/marta/desarme
capitulo: 3
estado: implementada
pasaje: Marta Desarme
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/habitacion-207]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Marta Desarme». Decisiones: D-11, D-13, D-39 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha intenta usar el cuchillo otra vez, pero Marta, con el brazo vendado, la desarma y la encierra en la 207.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Marta tiene el brazo vendado (esquema).
- Esquiva el cuchillo, agarra la muñeca de Samantha y se la retuerce hasta que suelta el cuchillo (esquema, D-13).
- El cuchillo desaparece del inventario (ya hecho en el enlace) y Marta la encierra en la 207; la cordura ya ha bajado −1 (D-36).
- No hay segunda herida: Marta no resulta herida (D-29).
- Samantha conserva el resto del inventario, también la llave (D-11).
- Va a `Habitación 207`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Perder cuchillo» del `.twee`.

## Prohibido
- Una segunda herida reflejada (D-29).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Derrota.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Perder cuchillo» del .twee hasta que el cuchillo cae, con «la estancia» (la escena es la recepción o la consulta), «la luz pálida de la estancia» (la consulta tiene luz quieta) y diálogos con raya. El final del .twee (se zafa y escapa al hall) choca con D-13 y el esquema (Marta la encierra en la 207): se sustituye por un borrador desde el esquema, aprobado por el autor tal cual (2026-12-05). Enlace «Mirar a su alrededor», como `Marta Atrapada`.
Sin variantes. Texto plano: la implementación lo traduce a Harlowe. El cuchillo ya ha salido del inventario y la cordura ha bajado −1 en el enlace de las opciones (D-13, D-36). -->
La respiración de Samantha se acelera.
El silencio de la estancia se rompe cuando saca el cuchillo y lo sostiene con ambas manos, temblorosa pero decidida.
La hoja refleja la luz pálida de la estancia.
Marta se detiene en seco.
Su mirada pasa del rostro de Samantha al cuchillo, y un gesto de molestia, casi de cansancio, cruza su rostro.
Con la mano derecha se toca el antebrazo izquierdo, cubierto por vendas frescas, justo donde Samantha la hirió antes.

(text-colour:red)[Enfermera Marta:] —Otra vez con eso…

Samantha retrocede un paso, sin bajar el arma.

(text-colour:yellow)[Samantha:] —No dejaré que me cojas…

Durante un segundo, ambas se observan, inmóviles.
Entonces Marta se lanza hacia adelante.
Samantha reacciona por instinto, girando el cuerpo y tratando de cortar en horizontal, pero la enfermera le agarra la muñeca antes de que logre completar el movimiento.
El impacto es seco.
Marta le retuerce el brazo con fuerza.
Samantha suelta un pequeño quejido de dolor.

(text-colour:yellow)[Samantha:] —Me haces daño…

Marta la mira con una calma inquietante, como si disfrutara del control.

(text-colour:red)[Enfermera Marta:] —¿No te han enseñado que no se juega con cuchillos?

El dolor recorre el brazo de Samantha como una corriente eléctrica.
Trata de liberarse, pero el agarre de Marta es firme, implacable.
Su respiración se vuelve entrecortada; el cuchillo tiembla entre sus dedos.
Finalmente, no puede resistir más: lo deja caer.
El sonido metálico del arma al chocar con el suelo resuena por toda la estancia.
Marta no la suelta. Aparta el cuchillo de una patada, lejos, fuera de su alcance, sin aflojar ni un ápice la presión sobre su muñeca.

(text-colour:red)[Enfermera Marta:] —Se acabó —dice, y su voz suena casi aliviada—. Se acabaron los juegos.

La arrastra fuera de la estancia sin mirarla siquiera. Samantha tropieza, se resiste, clava los talones en el suelo, pero el brazo retorcido le arranca cualquier intento de lucha.
No recuerda el camino. Solo el dolor en la muñeca y el taconeo implacable delante de ella.
Hasta que reconoce la puerta. La de su habitación.
Marta la empuja dentro sin contemplaciones. La puerta se cierra con un golpe seco y, al otro lado, una llave gira en la cerradura.
Clac.
Samantha se deja caer contra la pared, frotándose la muñeca dolorida. Mira sus manos vacías.
Ya no tiene nada con qué defenderse.

**Enlaces**
- «Mirar a su alrededor»: va a `Habitación 207`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
La respiración de Samantha se acelera.
El silencio de la estancia se rompe cuando saca el cuchillo y lo sostiene con ambas manos, temblorosa pero decidida.
La hoja refleja la luz pálida de la estancia.
Marta se detiene en seco.
Su mirada pasa del rostro de Samantha al cuchillo, y un gesto de molestia, casi de cansancio, cruza su rostro.
Con la mano derecha se toca el antebrazo izquierdo, cubierto por vendas frescas, justo donde Samantha la hirió antes.

(text-colour:red)[Enfermera Marta:] —Otra vez con eso…

Samantha retrocede un paso, sin bajar el arma.

(text-colour:yellow)[Samantha:] —No dejaré que me cojas…

Durante un segundo, ambas se observan, inmóviles.
Entonces Marta se lanza hacia adelante.
Samantha reacciona por instinto, girando el cuerpo y tratando de cortar en horizontal, pero la enfermera le agarra la muñeca antes de que logre completar el movimiento.
El impacto es seco.
Marta le retuerce el brazo con fuerza.
Samantha suelta un pequeño quejido de dolor.

(text-colour:yellow)[Samantha:] —Me haces daño…

Marta la mira con una calma inquietante, como si disfrutara del control.

(text-colour:red)[Enfermera Marta:] —¿No te han enseñado que no se juega con cuchillos?

El dolor recorre el brazo de Samantha como una corriente eléctrica.
Trata de liberarse, pero el agarre de Marta es firme, implacable.
Su respiración se vuelve entrecortada; el cuchillo tiembla entre sus dedos.
Finalmente, no puede resistir más: lo deja caer.
El sonido metálico del arma al chocar con el suelo resuena por toda la estancia.
Marta no la suelta. Aparta el cuchillo de una patada, lejos, fuera de su alcance, sin aflojar ni un ápice la presión sobre su muñeca. Samantha lo oye girar sobre las baldosas hasta detenerse.

(text-colour:red)[Enfermera Marta:] —Se acabó —dice, y su voz suena casi aliviada—. Se acabaron los juegos.

La arrastra fuera de la estancia sin mirarla siquiera. Samantha tropieza, se resiste, clava los talones en el suelo, pero el brazo retorcido le arranca cualquier intento de lucha.
No recuerda el camino. Solo el dolor en la muñeca y el taconeo implacable delante de ella. Y el olor a desinfectante de los pasillos.
Hasta que reconoce la puerta. La de su habitación.
Marta la empuja dentro sin contemplaciones. La puerta se cierra con un golpe seco y, al otro lado, una llave gira en la cerradura.
Clac.
Samantha se deja caer contra la pared, frotándose la muñeca dolorida. Mira sus manos vacías.
Ya no tiene nada con qué defenderse.

**Enlaces**
- «Mirar a su alrededor»: va a `Habitación 207`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Samantha lo oye girar sobre las baldosas hasta detenerse» (sonido del cuchillo apartado de una patada).
- «Y el olor a desinfectante de los pasillos» (olor; HOS-05; en el trayecto que no recuerda).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
