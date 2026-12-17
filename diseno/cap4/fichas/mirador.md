---
id: cap4/mirador
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (mirador, cheshire, papeles, lugares, fase)]
escribe_estado: [c4's mirador (guarda)]
salidas: [Campo Abierto, Fachada, Papeles, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Mirador». Decisiones: D4-03, D4-21 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Desde un sitio algo elevado, Samantha ve que no hay adónde ir: la isla, el agua, la niebla y, arriba, la mansión.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Primera visita** (guarda: `mirador` visitado): se ven el hospital, el agua alrededor y la niebla que oculta la otra orilla: no hay adónde ir (esquema, mensaje 2). En lo alto, la mansión con luces encendidas, que le resulta extraña. Ver la mansión no pone en marcha la cuenta atrás (D4-21).
- Algo blanco entre los arbustos, ladera abajo: el camino a los papeles, mientras queden sin leer.
- **Con Cheshire:** empuja hacia la mansión; si Samantha mira hacia los papeles, dice que es una pérdida de tiempo, pero no se lo impide.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Explicar la isla o la mansión.

## Tono
Desolación, y una curiosidad inquieta por la mansión.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Primera visita o repetida; con o sin Cheshire; papeles leídos o no; cuenta y persecución.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
