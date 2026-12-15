---
id: cap3/marta/atrapada
capitulo: 3
estado: implementada
pasaje: Marta Atrapada
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/habitacion-207]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Marta Atrapada». Decisiones: D-11, D-14, D-39 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha intenta esquivar a Marta otra vez, pero falla y Marta la encierra en la 207.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La huida falla: Marta agarra a Samantha y la encierra en su habitación 207 (esquema, D-14).
- La cordura ya ha bajado −1 en el enlace (D-36).
- Samantha conserva todo su inventario, también la llave (D-11, G-4).
- Va a `Habitación 207`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Atrapada» del `.twee`.
- MAR-02: la agarra por la muñeca.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11)

## Tono
Impotencia.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, «Atrapada» del .twee, en presente («Llegan», «la hace trastabillar», «arde»), con la mano sobre la muñeca (MAR-02, y casa con el final), la coma tras «la puerta» y «¿Adónde crees que vas?». Sin trayecto añadido hasta la planta 2 (decidido por el autor el 2026-12-05). Enlace «Mirar a su alrededor» (decidido por el autor, frente a «Continuar» o «Habitación 207»).
Sin variantes: Marta nunca llega aquí vendada (atrapada exige `esquive` gastado, así que el primer encuentro fue una huida y `cuchillo` no puede ser usado).
Texto plano: la implementación lo traduce a Harlowe. La cordura −1 ya va en el enlace de las opciones (D-36). -->
El corazón de Samantha late con fuerza mientras echa a correr tratando de pasar por uno de los lados de la enfermera. Cuando la ha superado y casi ha llegado a la puerta, una mano dura se cierra sobre su muñeca.

(text-colour:red)[Enfermera Marta:] —¿Adónde crees que vas? —La voz áspera de Marta resuena detrás de ella.

Samantha intenta zafarse, pero el apretón es como una garra.

(text-colour:red)[Enfermera Marta:] —Vas a dejar de dar problemas de una vez…

Sin darle oportunidad de responder, Marta la arrastra con brusquedad. El suelo frío se desliza bajo sus pies como si todo el edificio quisiera empujarla de vuelta a ese destino inevitable.
Llegan a una habitación. La misma en la que había despertado. Su *"celda disfrazada"*.
Marta abre la puerta con un gesto seco, la empuja dentro con una fuerza que la hace trastabillar, y cierra tras ella con un portazo.
Samantha se lleva la mano a la muñeca. El lugar donde la ha sujetado arde, enrojecido, palpitante por la presión. Afuera, el sonido metálico de una llave girando retumba como una sentencia.
Clac.
Silencio.
Está atrapada de nuevo.

**Enlaces**
- «Mirar a su alrededor»: va a `Habitación 207`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
El corazón de Samantha late con fuerza mientras echa a correr tratando de pasar por uno de los lados de la enfermera. Cuando la ha superado y casi ha llegado a la puerta, una mano dura se cierra sobre su muñeca.

(text-colour:red)[Enfermera Marta:] —¿Adónde crees que vas? —La voz áspera de Marta resuena detrás de ella.

Samantha intenta zafarse, pero el apretón es como una garra.

(text-colour:red)[Enfermera Marta:] —Vas a dejar de dar problemas de una vez…

Sin darle oportunidad de responder, Marta la arrastra con brusquedad. Las zapatillas de Samantha rechinan contra las baldosas. El suelo frío se desliza bajo sus pies como si todo el edificio quisiera empujarla de vuelta a ese destino inevitable.
Llegan a una habitación. La misma en la que había despertado. Su *“celda disfrazada”*.
Marta abre la puerta con un gesto seco, la empuja dentro con una fuerza que la hace trastabillar, y cierra tras ella con un portazo.
Samantha se lleva la mano a la muñeca. El lugar donde la ha sujetado arde, enrojecido, palpitante por la presión. Afuera, el sonido metálico de una llave girando retumba como una sentencia.
Clac.
Silencio.
Está atrapada de nuevo.

**Enlaces**
- «Mirar a su alrededor»: va a `Habitación 207`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Las zapatillas de Samantha rechinan contra las baldosas» (sonido; zapatillas de SAM-08, baldosas de HOS-05).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- Comillas rectas en `*"celda disfrazada"*` (AVISO de `revisar_texto.py`). Opciones: a) dejarlas; b) comillas tipográficas, `*“celda disfrazada”*`, como decidió el autor para `inicio` y `consulta-archivador` (2026-12-10); c) quitarlas y dejar solo la cursiva. **Resuelta por el autor (2026-12-10): b**, aplicada en la narración enriquecida.
