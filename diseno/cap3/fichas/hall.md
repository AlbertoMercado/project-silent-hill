---
id: cap3/hall
capitulo: 3
estado: implementada
pasaje: Hall
aprobacion: 2026-12-13
tipo: hub
personajes: [samantha, hartmann]
lugares: [hospital]
lee_estado: [$estado's cap3's consulta]
escribe_estado: [$estado's cap3's consulta (hartmann_sale a abierta, guarda)]
salidas: [cap3/hall/hartmann, cap3/hall/menu]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Hall». Decisiones: D-06, S-3 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Vuelta al hall desde cualquier sala: Samantha vuelve al centro de la planta 1 y elige otro destino.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es el hub único del capítulo: todas las salas vuelven aquí (D-06).
- La primera vez que `consulta` es hartmann_sale (vuelve de aseos, cafetería o biblioteca), muestra `_frag/cap3/hall/hartmann` y pasa a abierta, con guarda (S-3).
- Al final, el menú del hall.
- Un solo texto de vuelta, igual con cualquier cordura (decidido por el autor, T-060, DUDA a). Empieza «Samantha vuelve al hall principal», sin puerta que chirría: se vuelve también desde sitios sin puerta (decidido por el autor, T-060).
- No se muestra que Cheshire se ha ido al elegir otro destino mientras espera: su ausencia ya se nota en `Escalera` (decidido por el autor, T-060).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Salir» del `.twee` (la vuelta al hall), en versión breve.
- HOS-05.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Repetir la escena de Marta de Inicio.

## Tono
Breve; el hall como lugar de paso cada vez más familiar e inquietante.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Texto corto de vuelta; con hartmann_sale, después la escena de Hartmann y antes del menú, como en el `.twee` (decidido por el autor, T-060, en la ficha `hall-hartmann`).

## Narración
<!-- Texto del autor (T-060): versión breve de «Salir» del .twee, en presente, solo con recortes. La guarda de hartmann_sale la fija implementacion (S-3). -->
Samantha vuelve al hall principal. Sus pasos resuenan demasiado fuertes. Cada movimiento reverbera contra las paredes como si el lugar entero estuviera escuchando.
Se detiene. Mira en todas direcciones. Puertas cerradas, pasillos que se pierden en la oscuridad, una recepción en penumbra al fondo. Nadie. Nada. Y aun así, no puede sacudirse la sensación de que alguien —o algo— la observa desde lo alto.

(text-colour:yellow)[Samantha:] —Solo… sigue adelante.

(if: $estado's cap3's consulta is "hartmann_sale")[(display: "_frag/cap3/hall/hartmann")]
(display: "_frag/cap3/hall/menu")

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha vuelve al hall principal. Sus pasos resuenan demasiado fuerte. Cada movimiento reverbera contra las paredes como si el lugar entero estuviera escuchando.
Se detiene. Huele a desinfectante; sobre su cabeza, un fluorescente parpadea con un zumbido débil. Mira en todas direcciones. Puertas cerradas, pasillos que se pierden en la oscuridad, una recepción en penumbra al fondo. Nadie. Nada. Y aun así, no puede sacudirse la sensación de que alguien —o algo— la observa desde lo alto.

(text-colour:yellow)[Samantha:] —Solo… sigue adelante.

(if: $estado's cap3's consulta is "hartmann_sale")[(display: "_frag/cap3/hall/hartmann")]
(display: "_frag/cap3/hall/menu")

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Huele a desinfectante» (olor; HOS-05).
- «sobre su cabeza, un fluorescente parpadea con un zumbido débil» (luz y sonido; HOS-05).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- «Sus pasos resuenan demasiado fuertes»: con el verbo, lo normal es el adverbio. Opciones: a) dejarlo así; b) «resuenan demasiado fuerte»; c) «suenan demasiado fuertes en el silencio». **Resuelta por el autor (2026-12-10): b**, aplicada en la narración enriquecida.
