---
id: cap3/marta/desarme
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: []
escribe_estado: []
salidas: [cap3/habitacion-207]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Marta Desarme». Decisiones: D-11, D-13, D-39 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha intenta usar el cuchillo otra vez, pero Marta, con el brazo vendado, la desarma y la encierra en la 207.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Marta tiene el brazo vendado (esquema).
- Esquiva el cuchillo, agarra la muñeca de Samantha y se la retuerce hasta que suelta el cuchillo (esquema, D-13).
- El cuchillo desaparece del inventario (ya hecho en el enlace) y Marta la encierra en la 207; la cordura ya ha bajado −1 (D-36).
- No hay segunda herida: Marta no resulta herida (D-29).
- Samantha conserva el resto del inventario, también la llave (D-11).
- Va a `Habitación 207`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Perder cuchillo» del `.twee`.

## Prohibido
- Una segunda herida reflejada (D-29).
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Derrota.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

