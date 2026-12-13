---
id: cap3/patio
capitulo: 3
estado: implementada
pasaje: Patio
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, cheshire, derek]
lugares: [hospital]
lee_estado: []
escribe_estado: [en los enlaces: afinidad −10 o +10]
salidas: [cap3/patio/deportista, cap3/patio/cheshire, _frag/afinidad/cambiar]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Patio». Decisiones: D-26, D-43; HOS-04, M-14 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha sale al patio, sin vuelta atrás, y ve caer a un chico que corre.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Al salir al patio, todas las demás opciones quedan deshabilitadas: no se vuelve a entrar (esquema, D-43).
- Pacientes con ropa de hospital caminan cabizbajos, como seres sin alma; personal de enfermería acompaña o atiende a pacientes (esquema, HOS-04, M-14).
- Un chico corre alrededor del patio; Cheshire, escondida en unos arbustos, le hace señas para que se acerque (esquema).
- Antes de que Samantha se mueva, el chico tropieza y cae (esquema, DER-01).
- Opciones: ir a ayudar al chico (afinidad −10) o ir con Cheshire (afinidad +10), en el enlace (D-26).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- HOS-04: patio de cemento entre muros altos, bancos de hierro, batas largas, trajes azul claro; se ven las ventanas de la planta 3.

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Aire libre que no alivia; gente vacía.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Borrador desde el esquema (T-060): el .twee no tiene texto («Patio» vacío). HOS-04, HOS-08, DER-01 (sin descripción física ni nombre: DER-03), M-14. DUDA 1 (sin vuelta atrás): opción a, la puerta se cierra y no cede. DUDA 2 (rostros): opción a, la mirada resbala sobre las caras de los figurantes; la del chico sí se ve. Aprobado por el autor tal cual (2026-12-09).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha empuja la pequeña puerta escondida bajo la escalera. Las bisagras ceden con un gemido oxidado y una bocanada de aire frío le golpea la cara.
Por un instante, la luz la ciega.
Cuando sus ojos se acostumbran, ve un patio de cemento gris encerrado entre muros altos. Sobre ellos, un cielo blanquecino, sin sol, que no da calor.
Detrás de ella, la puerta se cierra con un golpe seco. Samantha se gira y tira del picaporte: no cede. Ya no hay vuelta atrás.
El aire libre debería aliviarla, pero no lo hace. El patio está lleno de gente y, aun así, apenas se oye nada.
Varias personas caminan en círculos, despacio, arrastrando los pies. Visten largas batas que les cubren hasta los tobillos y llevan la cabeza gacha, la mirada clavada en el suelo, como seres sin alma que vagan sin rumbo. Otras permanecen sentadas en los bancos de hierro, inmóviles, con las manos en el regazo.
Entre ellas se mueven algunos enfermeros con trajes azul claro. Uno sostiene del brazo a un paciente que apenas puede andar; otra se agacha junto a un banco y le habla en voz baja a alguien que no responde.
Samantha intenta fijarse en sus caras, pero la mirada le resbala sobre ellas, como si no terminaran de estar ahí.
Solo alguien rompe ese ritmo lento: un chico que corre alrededor del patio, pegado a los muros. Corre con los puños apretados y la respiración entrecortada, vuelta tras vuelta, como si lo persiguiera algo que solo él puede ver. A él sí puede verle la cara: roja por el esfuerzo, empapada en sudor.
Entonces, un movimiento entre los arbustos del fondo llama su atención. Entre las ramas asoma una melena negra de puntas descoloridas y una sonrisa que reconocería en cualquier parte. Cheshire. Agazapada, le hace señas con la mano para que se acerque.
Samantha duda.
Antes de que pueda moverse, el chico tropieza en plena carrera. Las piernas se le enredan y cae de bruces contra el cemento con un golpe sordo.
Ninguno de los pacientes levanta la vista.
El chico se queda en el suelo, jadeando. Entre los arbustos, Cheshire sigue haciéndole señas, cada vez con más impaciencia.

**Enlaces**
- «Ayudar al chico»: afinidad −10 (`_frag/afinidad/cambiar`, D-26) y va a `Patio Deportista`.
- «Ir con Cheshire»: afinidad +10 (`_frag/afinidad/cambiar`, D-26) y va a `Patio Cheshire`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha empuja la pequeña puerta escondida bajo la escalera. Las bisagras ceden con un gemido oxidado y una bocanada de aire frío le golpea la cara.
Por un instante, la luz la ciega.
Cuando sus ojos se acostumbran, ve un patio de cemento gris encerrado entre muros altos. Sobre ellos, un cielo blanquecino, sin sol, que no da calor.
Detrás de ella, la puerta se cierra con un golpe seco. Samantha se gira y tira del picaporte: no cede. Ya no hay vuelta atrás.
El aire libre debería aliviarla, pero no lo hace. El patio está lleno de gente y, aun así, apenas se oye nada. Solo el roce de los pies contra el cemento.
Varias personas caminan en círculos, despacio, arrastrando los pies. Visten largas batas que les cubren hasta los tobillos y llevan la cabeza gacha, la mirada clavada en el suelo, como seres sin alma que vagan sin rumbo. Otras permanecen sentadas en los bancos de hierro, inmóviles, con las manos en el regazo.
Entre ellas se mueven algunos enfermeros con trajes azul claro. Uno sostiene del brazo a un paciente que apenas puede andar; otra se agacha junto a un banco y le habla en voz baja a alguien que no responde.
Samantha intenta fijarse en sus caras, pero la mirada le resbala sobre ellas, como si no terminaran de estar ahí.
Solo alguien rompe ese ritmo lento: un chico que corre alrededor del patio, pegado a los muros. Corre con los puños apretados y la respiración entrecortada, vuelta tras vuelta, como si lo persiguiera algo que solo él puede ver. A él sí puede verle la cara: roja por el esfuerzo, empapada en sudor.
Entonces, un movimiento entre los arbustos del fondo llama su atención. Entre las ramas asoma una melena negra de puntas descoloridas y una sonrisa que reconocería en cualquier parte. Cheshire. Agazapada, le hace señas con la mano para que se acerque.
Samantha duda. El frío del suelo le sube por las piernas.
Antes de que pueda moverse, el chico tropieza en plena carrera. Las piernas se le enredan y cae de bruces contra el cemento con un golpe sordo.
Ninguno de los pacientes levanta la vista.
El chico se queda en el suelo, jadeando. Entre los arbustos, Cheshire sigue haciéndole señas, cada vez con más impaciencia.

**Enlaces**
- «Ayudar al chico»: afinidad −10 (`_frag/afinidad/cambiar`, D-26) y va a `Patio Deportista`.
- «Ir con Cheshire»: afinidad +10 (`_frag/afinidad/cambiar`, D-26) y va a `Patio Cheshire`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Solo el roce de los pies contra el cemento» (sonido; los pacientes que arrastran los pies, en la frase siguiente).
- «El frío del suelo le sube por las piernas» (temperatura; el aire frío y el cielo sin sol ya estaban).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
