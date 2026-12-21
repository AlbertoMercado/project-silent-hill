---
id: cap4/recapitulacion
capitulo: 4
estado: implementada
pasaje: Recapitulación
aprobacion: 2026-12-21
tipo: escena
personajes: [cheshire]
lugares: []
lee_estado: [$codigo]
escribe_estado: [$codigo (en el enlace, con _frag/codigo/comprobar)]
salidas: [Comprobación del código]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Recapitulación». Decisiones: D4-31 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Sin lugar: la oscuridad entre capítulos (CHE-08).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire, en la oscuridad, pide la clave para empezar el capítulo 4, como en el capítulo 3.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiquetas `inicio-capitulo`, `pedir-codigo` y `no-hud`.
- Cheshire pide «la clave», rompiendo la cuarta pared (CHE-08), como `Recapitulación` del cap. 3 (D-32). Al reintentar, la variante de segunda petición.
- Un campo de texto y el enlace de enviar, que valida con `_frag/codigo/comprobar` y va a `Comprobación del código` (común).
- El código esperado tiene cuatro piezas: PALABRA_REGISTRO_C_A (M-04). El texto no explica las piezas.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- La base es `Recapitulación` del cap. 3; el autor puede cambiar la referencia al capítulo.

## Prohibido
- Explicar el formato del código o sus piezas.
- Números de cordura o de afinidad en el texto (D-27).

## Tono
Como el cap. 3: Cheshire juguetona, de cara al lector.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Primera petición o reintento, como en el cap. 3 (D-32).

## Narración
<!-- El mismo texto que `Recapitulación` del cap. 3 (Capitulo 3/fuente/recapitulacion.twee), sin cambios: no nombra ningún capítulo (decidido por el autor, 2026-12-20). implementacion lo comparte en un fragmento común en vez de copiarlo (regla 7).
El campo de texto y el enlace «Entregar la clave» no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Primera petición:**
La oscuridad es densa, casi tangible. El aire está quieto, frío, y huele a cerrado.
En el centro de la habitación, apenas iluminada por un resplandor invisible, se distingue una figura: Cheshire, sentada de espaldas. Balancea las piernas, tarareando una melodía infantil que suena extrañamente distorsionada en el silencio.
De repente, la chica se detiene. La melodía se corta a media nota. Con un movimiento lento, gira la cabeza sobre el hombro. Su sonrisa pícara brilla en la penumbra.

(text-colour:purple)[Cheshire: ] —Así que has decidido volver, ¿eh? Muy bien… pero debes saber que el camino que hayas seguido es inalterable.

Se pone en pie despacio, sacudiéndose el polvo de las rodillas. Las motas flotan un instante en el resplandor. Su sonrisa se alarga, demasiado amplia, como si ocultara algo que no se atreve a decir en voz alta.

(text-colour:purple)[Cheshire: ] —Antes de dejarte continuar, necesito que me digas la clave. Vamos, no te hagas de rogar… seguro que te llevaste una al final del último capítulo, ¿no es así?

**Reintento (ya hay un código cargado):**
La oscuridad vibra como si respirara. Huele a polvo y a aire encerrado. En medio de ella, Cheshire tamborilea los dedos contra su propio brazo, mientras su pie golpea el suelo con un compás nervioso. Cada golpe de la bota suena seco, sin eco.
Da un par de vueltas alrededor del espacio vacío, casi como una fiera enjaulada.

(text-colour:purple)[Cheshire: ] —Vamos, vamos… ¿qué esperas? Enséñame una clave nueva. Quiero ver hasta dónde has llegado…

Se detiene de golpe, inclinándose hacia adelante. Su sonrisa se ensancha. Sus dientes apenas visibles brillan en la penumbra.

(text-colour:purple)[Cheshire: ] —No me hagas esperar. Odio esperar…

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Primera petición:**
La oscuridad es densa, casi tangible. El aire está quieto, frío, y huele a cerrado.
En el centro de la habitación, apenas iluminada por un resplandor invisible, se distingue una figura: Cheshire, sentada de espaldas. Balancea las piernas, tarareando una melodía infantil que suena extrañamente distorsionada en el silencio.
De repente, la chica se detiene. La melodía se corta a media nota. Con un movimiento lento, gira la cabeza sobre el hombro. Su sonrisa pícara brilla en la penumbra.

(text-colour:purple)[Cheshire: ] —Así que has decidido volver, ¿eh? Muy bien… pero debes saber que el camino que hayas seguido es inalterable.

Se pone en pie despacio, sacudiéndose el polvo de las rodillas. Las motas flotan un instante en el resplandor. Su sonrisa se alarga, demasiado amplia, como si ocultara algo que no se atreve a decir en voz alta.

(text-colour:purple)[Cheshire: ] —Antes de dejarte continuar, necesito que me digas la clave. Vamos, no te hagas de rogar… seguro que te llevaste una al final del último capítulo, ¿no es así?

**Reintento (ya hay un código cargado):**
La oscuridad vibra como si respirara. Huele a polvo y a aire encerrado. En medio de ella, Cheshire tamborilea los dedos contra su propio brazo, mientras su pie golpea el suelo con un compás nervioso. Cada golpe de la bota suena seco, sin eco.
Da un par de vueltas alrededor del espacio vacío, casi como una fiera enjaulada.

(text-colour:purple)[Cheshire: ] —Vamos, vamos… ¿qué esperas? Enséñame una clave nueva. Quiero ver hasta dónde has llegado…

Se detiene de golpe, inclinándose hacia adelante. Su sonrisa se ensancha. Sus dientes apenas visibles brillan en la penumbra.

(text-colour:purple)[Cheshire: ] —No me hagas esperar. Odio esperar…

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
