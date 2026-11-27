---
id: cap3/recepcion
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3's recepcion]
escribe_estado: [$estado's cap3's recepcion (guarda)]
salidas: [cap3/candado, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Recepción». Decisiones: D-12, D-28, D-38 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se asoma a la recepción vacía y descubre de dónde venía el destello: una llave en una vitrina con candado.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La recepción está vacía: Marta no está y nadie más ocupa el mostrador (D-28, HOS-09).
- La primera vez se describe todo el lugar, y Samantha se da cuenta de que el destello viene de una llave dentro de una vitrina de cristal cerrada con un candado de números (esquema, HOS-09).
- Puede inspeccionar el candado (`Candado`) o volver al hall.
- Solo se puede visitar mientras no tenga la llave (D-12).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- MAR-03: el mostrador de Marta.
- HOS-05.

## Prohibido
- Decir adónde ha ido Marta o por qué no está (D-28).
- Leer ya la etiqueta de la llave: se lee al cogerla.

## Tono
Curiosidad nerviosa; el silencio de un puesto vacío.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Visitas siguientes: texto corto, sin la descripción completa.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

