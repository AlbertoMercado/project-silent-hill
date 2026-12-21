---
id: cap4/caminos-menu
capitulo: 4
estado: implementada
pasaje: _frag/cap4/caminos
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha]
lugares: [exterior]
lee_estado: [la tabla de caminos de la ubicación; c4's fase]
escribe_estado: [en los enlaces, con _frag/cap4/mover]
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/caminos». Decisiones: D4-07, D4-09, D4-27 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Pinta los enlaces de los caminos de la ubicación actual.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Sin texto propio: pinta un enlace por fila de la tabla que acaba de mostrar la ubicación (regla 6).
- Cada enlace ejecuta `_frag/cap4/mover` con el destino, y va al destino o a `Ataque` (D4-30).
- En la persecución (`c4's fase` persecucion) solo pinta caminos; los que no «suben» llevan el ataque de la persecución (D4-27).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Texto narrativo propio.
- Cambiar estado fuera de los enlaces (regla 4).

## Tono
Sin texto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Sin texto propio: pinta los enlaces de la tabla de la ubicación (aceptado por el autor, 2026-12-20). -->
Sin texto propio.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Sin texto propio.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
