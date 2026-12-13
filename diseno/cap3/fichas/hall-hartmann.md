---
id: cap3/hall/hartmann
capitulo: 3
estado: implementada
pasaje: _frag/cap3/hall/hartmann
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, hartmann]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/hall/hartmann». Decisiones: D-06, S-3 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Hartmann sale de la sala de consultas; así Samantha sabe que la sala está vacía.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Ocurre una sola vez, la primera vez que Samantha vuelve al hall desde aseos, cafetería o biblioteca (D-06, S-3).
- Samantha ve al doctor Hartmann salir de la sala de consultas (esquema).
- Desbloquea «Entrar en la sala de consultas» (lo pinta el menú; texto de la ficha `destinos`).
- Queda ambiguo si Hartmann la ve: «No la ve, o finge no hacerlo» (EST-01; decidido por el autor, T-060, DUDA d).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- HAR-01: bata, gafas, porte sereno.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11)

## Tono
Observación sigilosa.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): el bloque de Hartmann de «Salir» del .twee, en presente, con «a mitad del hall». Entrada cambiada por el autor (2026-12-10, T-099, opción b): «Ha llegado a mitad del hall…», porque `Hall` ya dice «Se detiene» y «Solo… sigue adelante» justo antes; el mismo cambio, en la «Narración enriquecida». Va en `Hall` después del texto de vuelta y antes del menú. -->
Ha llegado a mitad del hall cuando escucha el crujido de una bisagra.
El doctor Hartmann sale de la sala de consultas, cerrándose la bata mientras avanza con paso firme. No la ve, o finge no hacerlo. Sus zapatos resuenan sobre el suelo encerado hasta perderse en la penumbra de otro pasillo.
Samantha gira la cabeza. La puerta de la consulta ha quedado entornada, apenas unos centímetros, pero lo suficiente para dejar escapar un hilo de luz amarillenta.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Ha llegado a mitad del hall cuando escucha el crujido de una bisagra.
El doctor Hartmann sale de la sala de consultas, cerrándose la bata mientras avanza con paso firme. No la ve, o finge no hacerlo. Sus zapatos resuenan sobre el suelo encerado hasta perderse en la penumbra de otro pasillo. El silencio vuelve a cerrarse sobre el hall.
Samantha gira la cabeza. La puerta de la consulta ha quedado entornada, apenas unos centímetros, pero lo suficiente para dejar escapar un hilo de luz amarillenta que se estira sobre las baldosas.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El silencio vuelve a cerrarse sobre el hall» (sonido).
- «que se estira sobre las baldosas» (luz; HOS-05).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
