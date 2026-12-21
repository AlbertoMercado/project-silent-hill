---
id: cap4/pullita
capitulo: 4
estado: implementada
pasaje: _frag/cap4/pullita
aprobacion: 2026-12-21
tipo: fragmento
personajes: [cheshire]
lugares: [exterior]
lee_estado: []
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/pullita». Decisiones: D4-15 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire suelta una pullita al volver con ella a un sitio donde ya estuvieron juntas.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Muestra una frase de `_datos/cap4/pullitas` con el formato de diálogo de Cheshire.
- No cambia estado: el −5 está en el enlace (`_frag/cap4/mover`).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Cambiar estado.

## Tono
Impaciencia.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Qué frase sale (una de la tabla).

## Narración
<!-- Propuesto por la IA (regla «Huecos», T-182) y aceptado por el autor (2026-12-20): solo el formato; la frase sale de `_datos/cap4/pullitas`.
Texto plano: la implementación lo traduce a Harlowe. -->
(text-colour:purple)[Cheshire: ] —[una frase de la tabla de pullitas]

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. La línea de relleno «—[una frase de la tabla de pullitas]» pasa a descripción, sin texto nuevo (T-193; forma aprobada por el autor el 2026-12-21). -->
**Una frase de `_datos/cap4/pullitas`, con el formato de diálogo de Cheshire:**
`(text-colour:purple)[Cheshire: ] —` y la frase.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
