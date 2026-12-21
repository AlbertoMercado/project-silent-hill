---
id: cap4/ataque
capitulo: 4
estado: implementada
pasaje: Ataque
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire, mujer]
lugares: [exterior]
lee_estado: [c4 (cheshire, lugar), reg (encuentro_cap2)]
escribe_estado: []
salidas: [Huida Cheshire, Fuera de Blackwood, Valla Rota, Campo Abierto, Mirador, Papeles, Lago, Fachada]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Ataque». Decisiones: D4-26, D4-27 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La mujer de la planta 3 alcanza a Samantha y la ataca.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La mujer la alcanza y la ataca (MUJ-01, MUJ-02). El −1 de cordura ya está aplicado (en el enlace, D-05).
- **Con Cheshire:** después del ataque, Cheshire se tira contra la mujer, casi bufando (el bufido de la charla 3), y le pide a Samantha que corra. La mujer se enfurece con ella: «¡Tú!», «¡Fuera!». Tras una trifulca, Cheshire tira de Samantha: «¿No te dije que corrieras? ¡Vamos!» (autor, 2026-12-20). Enlace → `Huida Cheshire`.
- **Sola:** se la quita de encima y huye gritando «¡Déjame en paz!». Empieza la persecución: caminos de `c4's lugar` en persecución.
- Sin el cuchillo: no hay opción de usarlo.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Gritos de la mujer a Cheshire que insinúen que las dos son Samantha («ladrona», «devuélveme mi cara») (MUJ-05, CHE-09).
- Detalle gráfico (N8).
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).

## Tono
Terror; con Cheshire, caos y una pizca de valentía felina.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Con Cheshire o sola. Sola: la descripción de la mujer según `encuentro_cap2` (si: la reconoce, «la misma de aquella vez»; no o desconocido: sin indicios) (autor, 2026-12-20).

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182) sobre el esquema (mensajes 7 y 8), aceptado por el autor (2026-12-20). Con los ajustes del autor (2026-12-20): «Devuelve…» mientras intenta arañarle la cara (MUJ-02, sin «mi cara»); sola, la descripción (MUJ-01) según `encuentro_cap2` y el destello azul entre los mechones; con Cheshire, «¡Corre!» sin nombre, «¡Tú!» señalándola, «¡Fuera!» al abalanzarse y «¿No te dije que corrieras? ¡Vamos!». No se nombra a la mujer ni hay detalle gráfico (N8). La mujer no grita a Cheshire nada que las iguale (MUJ-05, CHE-09). El enlace (a `Huida Cheshire` o los caminos en persecución) no va en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Siempre**
No hay aviso. Algo sale de entre la hierba y se le echa encima. Samantha cae de espaldas. Unas manos de uñas largas buscan su cara.

(text-colour:#cece3b)[Mujer] —Devuelve…

Samantha le sujeta las muñecas a duras penas. Las uñas se quedan a un palmo de su cara, casi rozándola.
**Sola:**
Samantha la empuja con todas sus fuerzas y consigue quitársela de encima.
**Sola, si la vio en el cap. 2 (`encuentro_cap2` si):**
Entonces la ve bien, y la reconoce. Es la misma de aquella vez: el pelo rubio y apagado cayéndole sobre la cara, la bata blanca, manchada y demasiado grande, la piel casi transparente, las uñas largas.
**Sola, si no la vio (no o desconocido):**
Entonces la ve bien: una mujer de pelo rubio y apagado que le cae sobre la cara, con una bata blanca, manchada y demasiado grande, la piel casi transparente y las uñas largas.
**Sola, sigue:**
La mujer se recompone despacio, sin dejar de mirarla. Entre los mechones que le tapan la cara, Samantha distingue un destello azulado.
Samantha echa a correr.

(text-colour:yellow)[Samantha:] —¡Déjame en paz!

**Con Cheshire (estado `acompana`):**
Entonces una figura se lanza contra la mujer y la aparta de un empujón. Es Cheshire, encorvada, con las manos como garras, bufando como un gato furioso.

(text-colour:purple)[Cheshire: ] —¡Corre!

La mujer se vuelve hacia ella. Al verla, estalla de rabia y la señala, como si de pronto se hubiera olvidado de Samantha.

(text-colour:#cece3b)[Mujer] —¡Tú! ¡Fuera!

Grita y se abalanza sobre Cheshire. Durante unos segundos todo es un forcejeo de brazos, pelo y gritos. Cuando por fin Cheshire consigue quitársela de encima, agarra a Samantha de la muñeca y echa a correr, tirando de ella.

(text-colour:purple)[Cheshire: ] —¿No te dije que corrieras? ¡Vamos!

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Siempre**
No hay aviso. Algo sale de entre la hierba y se le echa encima. Samantha cae de espaldas, y el golpe contra el suelo le vacía los pulmones. Unas manos de uñas largas buscan su cara.

(text-colour:#cece3b)[Mujer] —Devuelve…

Samantha le sujeta las muñecas a duras penas. Las uñas se quedan a un palmo de su cara, casi rozándola. Huele a humedad y a algo rancio.
**Sola:**
Samantha la empuja con todas sus fuerzas y consigue quitársela de encima.
**Sola, si la vio en el cap. 2 (`encuentro_cap2` si):**
Entonces la ve bien, y la reconoce. Es la misma de aquella vez: el pelo rubio y apagado cayéndole sobre la cara, la bata blanca, manchada y demasiado grande, la piel casi transparente, las uñas largas.
**Sola, si no la vio (no o desconocido):**
Entonces la ve bien: una mujer de pelo rubio y apagado que le cae sobre la cara, con una bata blanca, manchada y demasiado grande, la piel casi transparente y las uñas largas.
**Sola, sigue:**
La mujer se recompone despacio, sin dejar de mirarla. Entre los mechones que le tapan la cara, Samantha distingue un destello azulado.
Samantha echa a correr.

(text-colour:yellow)[Samantha:] —¡Déjame en paz!

**Con Cheshire (estado `acompana`):**
Entonces una figura se lanza contra la mujer y la aparta de un empujón. Es Cheshire, encorvada, con las manos como garras, bufando como un gato furioso.

(text-colour:purple)[Cheshire: ] —¡Corre!

La mujer se vuelve hacia ella. Al verla, estalla de rabia y la señala, como si de pronto se hubiera olvidado de Samantha.

(text-colour:#cece3b)[Mujer] —¡Tú! ¡Fuera!

Grita y se abalanza sobre Cheshire. Durante unos segundos todo es un forcejeo de brazos, pelo y gritos, y la hierba alrededor queda aplastada. Cuando por fin Cheshire consigue quitársela de encima, agarra a Samantha de la muñeca y echa a correr, tirando de ella.

(text-colour:purple)[Cheshire: ] —¿No te dije que corrieras? ¡Vamos!

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «y el golpe contra el suelo le vacía los pulmones» (tacto).
- «Huele a humedad y a algo rancio», la mujer (olor; sin detalle gráfico, N8).
- «y la hierba alrededor queda aplastada» (vista).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
