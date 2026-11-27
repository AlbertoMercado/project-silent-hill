---
id: cap3/marta/atrapada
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
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

