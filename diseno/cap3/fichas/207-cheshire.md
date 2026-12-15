---
id: cap3/207/cheshire
capitulo: 3
estado: implementada
pasaje: 207 Cheshire
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, cheshire]
lugares: [hab207]
lee_estado: [$estado's cap3 (escalera, acertijo)]
escribe_estado: [en el enlace: $estado's cap3's acertijo, afinidad +5; $estado's cap3's cheshire_207 (en el enlace de volver al hall)]
salidas: [cap3/cheshire/acertijo, _frag/afinidad/cambiar, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «207 Cheshire». Decisiones: D-10, D-26, D-40, D-41 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se acerca a la puerta y Cheshire se asoma: le reprocha que no fuera al patio o se burla de sus intentos de escapar.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Se abre la puerta y se asoma Cheshire; hay un pequeño diálogo (esquema).
- Si quiere, Samantha puede preguntarle por el acertijo, si lo lleva y no ha preguntado ya en la escalera: un enlace muestra `_frag/cap3/cheshire/acertijo` y suma +5 (D-10, D-41).
- Sea cual sea el diálogo, Samantha vuelve al hall (esquema).
- La afinidad de acercarse a la puerta (+10, y −10 por el reproche si `escalera` es visitada) va en el enlace de las subescenas que trae aquí, no en este pasaje (D-26, T-088).
- Si pregunta por el acertijo, Cheshire, que ya se alejaba, vuelve con un puente propio de la 207 antes del fragmento, que termina con su marcha (decidido por el autor, 2026-12-09).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- CHE-06.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Que este diálogo desbloquee el patio: solo lo hace la escalera (D-08).

## Tono
Ironía; hostil o burlona según el caso.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `escalera` visitada (Cheshire ya le enseñó el patio): le reprocha que no le haga caso y se marcha por el patio (esquema).
- Si no: se burla de sus vagos intentos de escapar y le dice que ella tiene la forma de salir (esquema).

## Narración
<!-- Borrador desde el esquema (T-060): el .twee no tiene texto («Puerta 207» vacío). Aprobado por el autor tal cual (2026-12-09). DUDA 1 (Cheshire tras el acertijo): opción a, puente «—¡Espera!» dentro del enlace antes de `_frag/cap3/cheshire/acertijo`. DUDA 2 (pista del caso 1): opción a, «las que nadie ve», sin desbloquear el patio (D-08).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Texto común de apertura (los dos casos)**
Samantha se acerca a la puerta despacio. Apoya la palma en el metal frío, a la altura de la mirilla, y contiene la respiración.

(text-colour:yellow)[Samantha:] —¿Cheshire?

Al otro lado, alguien ahoga una risita.
El cerrojo cede con un chasquido seco, el mismo que la encerró hace un rato, y la puerta se abre unos centímetros con un quejido de bisagras.
Por el hueco asoma una melena negra de puntas descoloridas. Después, unos ojos azules, intensos, enmarcados en maquillaje oscuro, y una sonrisa que parece no caberle en la cara.

(text-colour:purple)[Cheshire: ] —Toc, toc —canturrea Cheshire—. ¿Se puede?

**Caso 1. Burla (`escalera` sin visitar)**
Cheshire empuja la puerta del todo y se apoya en el marco, recorriendo la habitación con la mirada como quien visita un museo aburrido.

(text-colour:purple)[Cheshire: ] —Vaya, vaya. Así que este es el gran plan de fuga. —Ladea la cabeza—. Corres por los pasillos, te escondes, husmeas por aquí y por allá… ¿y dónde acabas? En el mismo cuarto de siempre.
(text-colour:yellow)[Samantha:] —No ha sido culpa mía —protesta Samantha—. Marta…
(text-colour:purple)[Cheshire: ] —Marta, Marta, Marta. —Cheshire pone los ojos en blanco—. Siempre hay una Marta, ¿no?

Da un par de saltitos hacia atrás, hasta el pasillo, y se lleva un dedo a los labios, como si fuera a contarle un secreto.

(text-colour:purple)[Cheshire: ] —¿Y si te dijera que yo sé cómo salir de aquí? De verdad, quiero decir. No dando vueltas como un ratón en un laberinto.
(text-colour:yellow)[Samantha:] —¿Cómo?
(text-colour:purple)[Cheshire: ] —Ah, ah. —Agita el índice—. Si yo fuera tú, dejaría de mirar las puertas que no se abren… y empezaría a buscar las que nadie ve.

Le guiña un ojo, se da la vuelta y echa a andar por el pasillo, canturreando entre dientes.
**Caso 2. Reproche (`escalera` visitada)**
Cheshire no entra. Se queda en el umbral, con los brazos cruzados y la sonrisa apagándose poco a poco.

(text-colour:purple)[Cheshire: ] —Te enseñé la puerta del patio. Te dije que te esperaba fuera. —Golpea el suelo con la punta de la bota—. ¿Y qué haces tú? Volver a dejarte atrapar.
(text-colour:yellow)[Samantha:] —Yo… no podía irme sin más —murmura Samantha.
(text-colour:purple)[Cheshire: ] —¿No podías? —la corta Cheshire—. ¿O no querías? Porque desde aquí parece que te gusta que Marta te arrastre de vuelta a tu jaula.

Samantha baja la mirada. No encuentra respuesta.
Cheshire suelta un suspiro largo y teatral, y se aparta del marco.

(text-colour:purple)[Cheshire: ] —Pues nada. Haz lo que quieras, como siempre. Yo me voy al patio. Si algún día decides hacerme caso, ya sabes dónde estoy.

Se da la vuelta y echa a andar por el pasillo sin mirar atrás.

**Enlaces**
- «Preguntarle por el acertijo»: solo si `acertijo` es encontrado. Pasa `acertijo` a preguntado, suma afinidad +5 (`_frag/afinidad/cambiar`, D-10, D-41) y muestra en la misma escena, por este orden, el puente y `_frag/cap3/cheshire/acertijo`. Después desaparece.
  Puente (los dos casos): «—¡Espera! —Cheshire se detiene a unos pasos y se vuelve, con una ceja alzada.»
- «Volver al hall»: va a `Hall` (Samantha sale de la habitación, T-084).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común de apertura (los dos casos)**
Samantha se acerca a la puerta despacio. Apoya la palma en el metal frío, a la altura de la mirilla, y contiene la respiración.

(text-colour:yellow)[Samantha:] —¿Cheshire?

Al otro lado, alguien ahoga una risita.
El cerrojo cede con un chasquido seco, el mismo que la encerró hace un rato, y la puerta se abre unos centímetros con un quejido de bisagras.
Por el hueco asoma una melena negra de puntas descoloridas. Después, unos ojos azules, intensos, enmarcados en maquillaje oscuro, y una sonrisa que parece no caberle en la cara.

(text-colour:purple)[Cheshire: ] —Toc, toc —canturrea Cheshire—. ¿Se puede?

**Caso 1. Burla (`escalera` sin visitar)**
Cheshire empuja la puerta del todo y se apoya en el marco, recorriendo la habitación con la mirada como quien visita un museo aburrido.

(text-colour:purple)[Cheshire: ] —Vaya, vaya. Así que este es el gran plan de fuga. —Ladea la cabeza—. Corres por los pasillos, te escondes, husmeas por aquí y por allá… ¿y dónde acabas? En el mismo cuarto de siempre.
(text-colour:yellow)[Samantha:] —No ha sido culpa mía —protesta Samantha—. Marta…
(text-colour:purple)[Cheshire: ] —Marta, Marta, Marta. —Cheshire pone los ojos en blanco—. Siempre hay una Marta, ¿no?

Da un par de saltitos hacia atrás, hasta el pasillo, y se lleva un dedo a los labios, como si fuera a contarle un secreto.

(text-colour:purple)[Cheshire: ] —¿Y si te dijera que yo sé cómo salir de aquí? De verdad, quiero decir. No dando vueltas como un ratón en un laberinto.
(text-colour:yellow)[Samantha:] —¿Cómo?
(text-colour:purple)[Cheshire: ] —Ah, ah. —Agita el índice—. Si yo fuera tú, dejaría de mirar las puertas que no se abren… y empezaría a buscar las que nadie ve.

Le guiña un ojo, se da la vuelta y echa a andar por el pasillo, canturreando entre dientes. La melodía se pierde poco a poco bajo el zumbido de los fluorescentes.
**Caso 2. Reproche (`escalera` visitada)**
Cheshire no entra. Se queda en el umbral, con los brazos cruzados y la sonrisa apagándose poco a poco.

(text-colour:purple)[Cheshire: ] —Te enseñé la puerta del patio. Te dije que te esperaba fuera. —Golpea el suelo con la punta de la bota—. ¿Y qué haces tú? Volver a dejarte atrapar.
(text-colour:yellow)[Samantha:] —Yo… no podía irme sin más —murmura Samantha.
(text-colour:purple)[Cheshire: ] —¿No podías? —la corta Cheshire—. ¿O no querías? Porque desde aquí parece que te gusta que Marta te arrastre de vuelta a tu jaula.

Samantha baja la mirada. No encuentra respuesta.
Cheshire suelta un suspiro largo y teatral, y se aparta del marco.

(text-colour:purple)[Cheshire: ] —Pues nada. Haz lo que quieras, como siempre. Yo me voy al patio. Si algún día decides hacerme caso, ya sabes dónde estoy.

Se da la vuelta y echa a andar por el pasillo sin mirar atrás. Sus botas resuenan sobre las baldosas hasta que el silencio se las traga.

**Enlaces**
- «Preguntarle por el acertijo»: solo si `acertijo` es encontrado. Pasa `acertijo` a preguntado, suma afinidad +5 (`_frag/afinidad/cambiar`, D-10, D-41) y muestra en la misma escena, por este orden, el puente y `_frag/cap3/cheshire/acertijo`. Después desaparece.
  Puente (los dos casos): «—¡Espera! —Cheshire se detiene a unos pasos y se vuelve, con una ceja alzada.»
- «Volver al hall»: va a `Hall` (Samantha sale de la habitación, T-084).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Caso 1: «La melodía se pierde poco a poco bajo el zumbido de los fluorescentes» (sonido; HOS-05).
- Caso 2: «Sus botas resuenan sobre las baldosas hasta que el silencio se las traga» (sonido; la bota ya sale en el caso 2, las baldosas en HOS-05).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
