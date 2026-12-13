---
id: cap3/recapitulacion
capitulo: 3
estado: implementada
pasaje: Recapitulación
aprobacion: 2026-12-13
tipo: escena
personajes: [cheshire]
lugares: []
lee_estado: [$codigo]
escribe_estado: [$codigo (en el enlace, con _frag/codigo/comprobar)]
salidas: [_frag/codigo/comprobar, Comprobación del código]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Recapitulación». Decisiones: D-01, D-32, D-46 (diseno/cap3/diseno.md). Variante de reintento: T-054 (2026-12-02).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Ruptura de la cuarta pared: Cheshire, en la oscuridad, pide al lector la clave con la que terminó el capítulo 2.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es la primera pantalla del capítulo, tras el aviso de contenido (etiquetas `inicio-capitulo`, `pedir-codigo` y `no-hud`).
- Cheshire aparece en una oscuridad y pide «la clave», como entre capítulos (CHE-08); habla al lector, no a Samantha.
- Hay un campo de texto para escribir el código y un enlace para enviarlo, que lleva a `Comprobación del código` (D-32).
- La reacción al código no está aquí: es común (T-054).
- Cheshire dice «clave», no «código de seguridad» ni «código nuevo»; el enlace de enviar dice «Entregar la clave» (decidido por el autor, T-060).
- Cheshire no le da género al lector: «no te hagas de rogar» en lugar de «no seas tímida» (decidido por el autor, T-060).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: el texto de «Recapitulación» del `.twee`; para la variante de reintento, el de «Nuevo código» (Cheshire tamborilea los dedos contra su brazo, golpea el suelo con el pie, da vueltas; «—Vamos, vamos… ¿qué esperas? Enséñame un código nuevo…», «—No me hagas esperar. Odio esperar…»). Erratas: «En medio de ella, Cheshire, tamborilea» → sin la coma tras «Cheshire»; `[Cheshire ]:` → `[Cheshire: ] —` (estilo.md). «Sus colmillos» no está en CHE-01: pasa a «Sus dientes», como imagen y no como rasgo (decidido por el autor, T-060, opción b).
- El tono de Cheshire de CHE-06 (ironía, preguntas, frases abiertas).

## Prohibido
- Decir qué clave es o dar pistas: eso solo lo hacen las reacciones comunes desde el tercer fallo (D-32).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Juguetón e inquietante; la cuarta pared rota como en el final de los caps. 1 y 2.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Primera vez (`$codigo` aún no es un datamap): el texto de «Recapitulación» del `.twee`.
- Reintento (`$codigo is a datamap`: ya se envió un código no válido y `Comprobación del código` devolvió aquí): segunda petición, impaciente, sin repetir «Así que has decidido volver…»; base «Nuevo código» del `.twee` (decidido por el autor, T-054, DUDA-10 a). El campo de texto y el enlace de enviar son los mismos en las dos variantes.

## Narración
<!-- Texto del autor (T-060): base del .twee con las correcciones aceptadas. El campo y el enlace de enviar siguen el contrato de docs/CODIGO-ENCADENADO.md §5; los escribe implementacion. -->
(if: $codigo is a datamap)[
La oscuridad vibra como si respirara. En medio de ella, Cheshire tamborilea los dedos contra su propio brazo, mientras su pie golpea el suelo con un compás nervioso.
Da un par de vueltas alrededor del espacio vacío, casi como una fiera enjaulada.

(text-colour:purple)[Cheshire: ] —Vamos, vamos… ¿qué esperas? Enséñame una clave nueva. Quiero ver hasta dónde has llegado…

Se detiene de golpe, inclinándose hacia adelante. Su sonrisa se ensancha. Sus dientes apenas visibles brillan en la penumbra.

(text-colour:purple)[Cheshire: ] —No me hagas esperar. Odio esperar…
]
(else:)[
La oscuridad es densa, casi tangible.  
En el centro de la habitación, apenas iluminada por un resplandor invisible, se distingue una figura: Cheshire, sentada de espaldas. Balancea las piernas, tarareando una melodía infantil que suena extrañamente distorsionada en el silencio.
De repente, la chica se detiene. Con un movimiento lento, gira la cabeza sobre el hombro. Su sonrisa pícara brilla en la penumbra.

(text-colour:purple)[Cheshire: ] —Así que has decidido volver, ¿eh? Muy bien… pero debes saber que el camino que hayas seguido es inalterable.

Se pone en pie despacio, sacudiéndose el polvo de las rodillas. Su sonrisa se alarga, demasiado amplia, como si ocultara algo que no se atreve a decir en voz alta.  

(text-colour:purple)[Cheshire: ] —Antes de dejarte continuar, necesito que me digas la clave. Vamos, no te hagas de rogar… seguro que te llevaste una al final del último capítulo, ¿no es así?
]

(input: bind $codigo_capitulo_anterior)
(link: "Entregar la clave")[(go-to: "Comprobación del código")]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if: $codigo is a datamap)[
La oscuridad vibra como si respirara. Huele a polvo y a aire encerrado. En medio de ella, Cheshire tamborilea los dedos contra su propio brazo, mientras su pie golpea el suelo con un compás nervioso. Cada golpe de la bota suena seco, sin eco.
Da un par de vueltas alrededor del espacio vacío, casi como una fiera enjaulada.

(text-colour:purple)[Cheshire: ] —Vamos, vamos… ¿qué esperas? Enséñame una clave nueva. Quiero ver hasta dónde has llegado…

Se detiene de golpe, inclinándose hacia adelante. Su sonrisa se ensancha. Sus dientes apenas visibles brillan en la penumbra.

(text-colour:purple)[Cheshire: ] —No me hagas esperar. Odio esperar…
]
(else:)[
La oscuridad es densa, casi tangible. El aire está quieto, frío, y huele a cerrado.
En el centro de la habitación, apenas iluminada por un resplandor invisible, se distingue una figura: Cheshire, sentada de espaldas. Balancea las piernas, tarareando una melodía infantil que suena extrañamente distorsionada en el silencio.
De repente, la chica se detiene. La melodía se corta a media nota. Con un movimiento lento, gira la cabeza sobre el hombro. Su sonrisa pícara brilla en la penumbra.

(text-colour:purple)[Cheshire: ] —Así que has decidido volver, ¿eh? Muy bien… pero debes saber que el camino que hayas seguido es inalterable.

Se pone en pie despacio, sacudiéndose el polvo de las rodillas. Las motas flotan un instante en el resplandor. Su sonrisa se alarga, demasiado amplia, como si ocultara algo que no se atreve a decir en voz alta.  

(text-colour:purple)[Cheshire: ] —Antes de dejarte continuar, necesito que me digas la clave. Vamos, no te hagas de rogar… seguro que te llevaste una al final del último capítulo, ¿no es así?
]

(input: bind $codigo_capitulo_anterior)
(link: "Entregar la clave")[(go-to: "Comprobación del código")]

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Reintento: «Huele a polvo y a aire encerrado» (olor de la oscuridad).
- Reintento: «Cada golpe de la bota suena seco, sin eco» (sonido; botas de CHE-02).
- Primera vez: «El aire está quieto, frío, y huele a cerrado» (temperatura y olor).
- Primera vez: «La melodía se corta a media nota» (sonido).
- Primera vez: «Las motas flotan un instante en el resplandor» (luz; sigue al polvo de las rodillas del texto base).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
