---
id: cap3/patio/sandwich
capitulo: 3
estado: implementada
pasaje: Patio Sándwich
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
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Patio Sándwich». Decisiones: D-23, D-43; DER-01 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
El chico rechaza con furia el sándwich, acusa a Samantha de ofrecerle drogas y los enfermeros se lo llevan.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- El chico mira el sándwich un momento y la furia se apodera de él: lo tira a un lado (DER-01).
- Le recrimina si le está ofreciendo drogas y qué se cree: él nunca ha aceptado esas sustancias (DER-01).
- Unos enfermeros intervienen antes de que haga nada más y se lo llevan mientras se revuelve (DER-01).
- Sigue a `Patio Cheshire`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Presentarlo como un «loco peligroso» (DER-02, N8).

## Tono
Choque violento y súbito.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Borrador desde el esquema y DER-01 (T-060): el .twee no tiene texto. Sin amenaza a Samantha (DER-02, N8): grita, se le quiebra la voz, se revuelve. Aprobado por el autor tal cual (2026-12-09).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha recuerda el sándwich que lleva guardado. Lo saca y se agacha junto al chico.

(text-colour:yellow)[Samantha:] —Toma. Quizá te venga bien comer algo.

El chico levanta la cabeza. Mira el sándwich durante un momento largo, inmóvil, con la respiración todavía agitada. Algo cambia en sus ojos.
De un manotazo, se lo arranca de la mano y lo lanza a un lado. El sándwich rueda por el cemento hasta detenerse junto a un banco.

(text-colour:green)[Deportista:] —¿Qué es esto? —Se pone en pie de golpe, tambaleándose, con la cara roja de furia—. ¿Me estás ofreciendo drogas? ¿Eso es lo que es?
(text-colour:yellow)[Samantha:] —¿Qué? No, yo solo…
(text-colour:green)[Deportista:] —¿Quién te crees que eres? ¡Yo nunca he aceptado esas sustancias! ¡Nunca! —La voz se le quiebra—. ¿Me oyes? ¡Nunca!

Grita tan fuerte que, por primera vez, algunos pacientes se detienen y giran la cabeza.
Antes de que pueda hacer nada más, dos enfermeros aparecen a su lado y lo sujetan por los brazos. El chico se revuelve, patalea, intenta zafarse.

(text-colour:green)[Deportista:] —¡Soltadme! ¡No he tomado nada!

Los enfermeros no dicen una palabra. Lo arrastran hacia una puerta lateral del edificio, y sus gritos se apagan en cuanto se cierra tras ellos.
El silencio vuelve al patio como si nunca se hubiera ido. Los pacientes retoman sus círculos.
Samantha se queda allí, con el corazón desbocado y la mano todavía temblando en el aire.
Desde los arbustos, Cheshire sigue haciéndole señas.
**Enlace**
- «Ir con Cheshire»: va a `Patio Cheshire` (el sándwich ya salió del inventario en el enlace de `Patio Deportista`).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha recuerda el sándwich que lleva guardado. Lo saca y se agacha junto al chico.

(text-colour:yellow)[Samantha:] —Toma. Quizá te venga bien comer algo.

El chico levanta la cabeza. Mira el sándwich durante un momento largo, inmóvil, con la respiración todavía agitada. Algo cambia en sus ojos.
De un manotazo, se lo arranca de la mano y lo lanza a un lado. El sándwich rueda por el cemento hasta detenerse junto a un banco.

(text-colour:green)[Deportista:] —¿Qué es esto? —Se pone en pie de golpe, tambaleándose, con la cara roja de furia—. ¿Me estás ofreciendo drogas? ¿Eso es lo que es?
(text-colour:yellow)[Samantha:] —¿Qué? No, yo solo…
(text-colour:green)[Deportista:] —¿Quién te crees que eres? ¡Yo nunca he aceptado esas sustancias! ¡Nunca! —La voz se le quiebra—. ¿Me oyes? ¡Nunca!

Grita tan fuerte que, por primera vez, algunos pacientes se detienen y giran la cabeza.
Antes de que pueda hacer nada más, dos enfermeros aparecen a su lado y lo sujetan por los brazos. El chico se revuelve, patalea, intenta zafarse.

(text-colour:green)[Deportista:] —¡Soltadme! ¡No he tomado nada!

Los enfermeros no dicen una palabra. Lo arrastran hacia una puerta lateral del edificio, y sus gritos se apagan en cuanto se cierra tras ellos con un golpe seco.
El silencio vuelve al patio como si nunca se hubiera ido. Los pacientes retoman sus círculos.
Samantha se queda allí, con el corazón desbocado y la mano todavía temblando en el aire.
Desde los arbustos, Cheshire sigue haciéndole señas.
**Enlace**
- «Ir con Cheshire»: va a `Patio Cheshire` (el sándwich ya salió del inventario en el enlace de `Patio Deportista`).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «con un golpe seco», al cerrarse la puerta lateral (sonido).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
