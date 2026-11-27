---
id: cap3/207/cheshire
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: [hab207]
lee_estado: [$estado's cap3 (escalera, acertijo)]
escribe_estado: [en el enlace: $estado's cap3's acertijo, afinidad +5]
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
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

