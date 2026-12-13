---
id: cap3/escalera/susto
capitulo: 3
estado: implementada
pasaje: _frag/cap3/escalera/susto
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's encuentro, $estado's cap3's cheshire_207]
escribe_estado: []
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/escalera/susto». Decisiones: D-09, D-42, D-33 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha empieza a subir, percibe algo en la oscuridad y Cheshire salta y la asusta.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha pone un pie en el primer peldaño (esquema).
- Percibe algo que se mueve en la oscuridad de los pisos superiores, lo que la inquieta más (esquema).
- Ve un destello azul y algo salta hacia ella: es Cheshire; Samantha cae de espaldas (esquema).
- Cheshire se siente culpable, se acerca y le pide perdón (esquema).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Susto Escaleras» y «Susto Escaleras Version 2» del `.twee`.
- CHE-06.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Explicar las incoherencias del lugar o de las heridas (M-07)

## Tono
Miedo súbito y luego culpa juguetona.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `encuentro` del cap. 2 es si: al pisar el peldaño tiene un pequeño recuerdo de la mujer de la planta 3 y un escalofrío (esquema).
- Si no (también UNKNOWN, D-33): siente inquietud al ver la oscuridad de los pisos superiores (esquema).
- Si ya se vio con Cheshire en la 207 antes de esta primera visita a la escalera: una línea de Cheshire que lo recuerda (DUDA de `escalera` resuelta por el autor el 2026-12-03, opción b). `cheshire_207` es vista (D-42).

## Narración
<!-- Texto del autor (T-060): base, «Susto Escaleras» y «Susto Escaleras Version 2» del .twee, en presente, hasta que Samantha asiente; la revelación de la puerta del patio va en `_frag/cap3/escalera/patio` (D-09). Añadidos: la línea de la 207, mirarse los dedos tras el golpe (adelantado) y «a regañadientes». Aprobado por el autor (2026-12-03).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Inicio (todos los casos)**

Samantha se acerca despacio a la escalera. Su pie se posa sobre el primer peldaño, y una punzada le recorre la espalda.

**Si se cruzó con la mujer de la planta 3 (`encuentro` del cap. 2 es sí)**

El recuerdo del tercer piso, de aquella mujer de movimientos antinaturales, todavía la persigue.

**Si no (también UNKNOWN)**

No sabría explicarlo, pero se siente observada por alguien en la oscuridad.

**Común**

Le tiemblan las piernas.
Alza la vista hacia la oscuridad que cubre los pisos superiores. Allí, en la penumbra, algo parece moverse. Una silueta.
Se le agita la respiración.

*Con la mujer:* (text-colour:yellow)[Samantha:] —No… no puede ser…
*Sin ella:* (text-colour:yellow)[Samantha:] —¿Qué es eso…?

Entrecierra los ojos, intentando distinguir si de verdad hay alguien… o si su mente le está jugando otra mala pasada. Entonces, un destello azul. La figura se inclina y, de pronto, salta hacia ella.
(text-colour:purple)[Cheshire: ] —¡Buu!
El grito retumba justo antes de que un cuerpo aterrice con agilidad frente a Samantha.
La sorpresa es tan brutal que las piernas le fallan. Tropieza hacia atrás y la cabeza le choca contra la pared con un golpe seco. Samantha gime y se lleva una mano a la nuca. Se mira los dedos: no hay sangre. Cuando alza la mirada, la rabia le hierve en los ojos.
Cheshire está al pie de la escalera, con las manos tapándose la boca, como una niña que ha llevado una broma demasiado lejos.
(text-colour:yellow)[Samantha:] —¿Qué demonios crees que estás haciendo?
Cheshire corre hacia ella y junta las manos frente a la cara, en un gesto teatral de disculpa.
(text-colour:purple)[Cheshire: ] —¡Lo siento, lo siento! No pensé que te asustarías tanto…

**Si ya se vieron en la 207 (`cheshire_207` es vista)**

(text-colour:purple)[Cheshire: ] —Primero te abro la puerta de tu cuarto y ahora te tiro al suelo —añade, con una mueca—. Una de cal y otra de arena, ¿eh?

**Común**

Samantha la fulmina con la mirada.

**Con la mujer**

(text-colour:yellow)[Samantha:] —Creía que eras otra persona…
Cheshire arquea una ceja y ladea la cabeza, con genuina curiosidad.
(text-colour:purple)[Cheshire: ] —¿Y quién iba a ser?
(text-colour:yellow)[Samantha:] —Olvídalo…

**Final (todos los casos)**

Una sonrisa traviesa vuelve a los labios de Cheshire, como si la tensión se hubiera desvanecido de un plumazo.
(text-colour:purple)[Cheshire: ] —Te lo compensaré, ¿vale? Todavía quieres salir de aquí, ¿verdad?
Samantha, todavía frotándose la nuca, asiente a regañadientes.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Inicio (todos los casos)**

Samantha se acerca despacio a la escalera. Su pie se posa sobre el primer peldaño, y una punzada le recorre la espalda.

**Si se cruzó con la mujer de la planta 3 (`encuentro` del cap. 2 es sí)**

El recuerdo del tercer piso, de aquella mujer de movimientos antinaturales, todavía la persigue.

**Si no (también UNKNOWN)**

No sabría explicarlo, pero se siente observada por alguien en la oscuridad.

**Común**

Le tiemblan las piernas. Desde arriba le llega un aire más frío.
Alza la vista hacia la oscuridad que cubre los pisos superiores. Allí, en la penumbra, algo parece moverse. Una silueta.
Se le agita la respiración.

*Con la mujer:* (text-colour:yellow)[Samantha:] —No… no puede ser…
*Sin ella:* (text-colour:yellow)[Samantha:] —¿Qué es eso…?

Entrecierra los ojos, intentando distinguir si de verdad hay alguien… o si su mente le está jugando otra mala pasada. Entonces, un destello azul. La figura se inclina y, de pronto, salta hacia ella.
(text-colour:purple)[Cheshire: ] —¡Buu!
El grito retumba justo antes de que un cuerpo aterrice con agilidad frente a Samantha.
La sorpresa es tan brutal que las piernas le fallan. Tropieza hacia atrás y la cabeza le choca contra la pared con un golpe seco. Samantha gime y se lleva una mano a la nuca. El golpe le deja un zumbido en los oídos. Se mira los dedos: no hay sangre. Cuando alza la mirada, la rabia le hierve en los ojos.
Cheshire está al pie de la escalera, con las manos tapándose la boca, como una niña que ha llevado una broma demasiado lejos.
(text-colour:yellow)[Samantha:] —¿Qué demonios crees que estás haciendo?
Cheshire corre hacia ella y junta las manos frente a la cara, en un gesto teatral de disculpa.
(text-colour:purple)[Cheshire: ] —¡Lo siento, lo siento! No pensé que te asustarías tanto…

**Si ya se vieron en la 207 (`cheshire_207` es vista)**

(text-colour:purple)[Cheshire: ] —Primero te abro la puerta de tu cuarto y ahora te tiro al suelo —añade, con una mueca—. Una de cal y otra de arena, ¿eh?

**Común**

Samantha la fulmina con la mirada.

**Con la mujer**

(text-colour:yellow)[Samantha:] —Creía que eras otra persona…
Cheshire arquea una ceja y ladea la cabeza, con genuina curiosidad.
(text-colour:purple)[Cheshire: ] —¿Y quién iba a ser?
(text-colour:yellow)[Samantha:] —Olvídalo…

**Final (todos los casos)**

Una sonrisa traviesa vuelve a los labios de Cheshire, como si la tensión se hubiera desvanecido de un plumazo.
(text-colour:purple)[Cheshire: ] —Te lo compensaré, ¿vale? Todavía quieres salir de aquí, ¿verdad?
Samantha, todavía frotándose la nuca, asiente a regañadientes.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Desde arriba le llega un aire más frío» (temperatura; en el texto común, antes de alzar la vista hacia los pisos superiores).
- «El golpe le deja un zumbido en los oídos» (sonido; consecuencia del golpe contra la pared, que ya estaba).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
