---
id: cap4/papeles-lectura
capitulo: 4
estado: implementada
pasaje: Papeles Lectura
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha]
lugares: [exterior]
lee_estado: [$lectura]
escribe_estado: [en el enlace de cerrar: $estado's verdad (lector), c4 (papeles, pasos), afinidad −5 si completa]
salidas: [Papeles Cierre]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Papeles Lectura». Decisiones: D4-17, D4-20, D4-22 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha lee el expediente, o escucha la cinta, página a página.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiqueta `no-hud`. Muestra `_frag/verdad/pagina` y `_frag/verdad/navegacion` (docs/VERDAD.md).
- **Fragmento 2, primera página:** antes de la hoja, una línea en que Samantha pulsa el botón de play (autor; borrador del fragmento 2).
- Enlace de cerrar → `Papeles Cierre`, con `_frag/verdad/completar`; si la lectura fue completa: `papeles` leidos y afinidad −5 (D4-20); en la cuenta, gasta un paso (D4-22).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Texto del fragmento (vive en shared/verdad/).

## Tono
El del documento.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Fragmento 1 o 2 (la línea del play solo en el 2).

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182), aceptado por el autor (2026-12-20): la línea del play, marco del fragmento 2 (`diseno/verdad/_borrador-fragmento-2.md`); enlaza con «[clic; siseo de la cinta]» de la página 1. Con el expediente no hay texto propio: la página, como en el cap. 3 (`Expediente`).
El lector (`_frag/verdad/pagina`, `_frag/verdad/navegacion`) y el enlace de cerrar no van en el texto.
Texto plano: la implementación lo traduce a Harlowe. -->
**Fragmento 2, solo antes de la primera página:**
Samantha coge la grabadora. Está fría y húmeda. Duda un momento y pulsa el botón de play.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Fragmento 2, solo antes de la primera página:**
Samantha coge la grabadora. Está fría y húmeda, y pesa más de lo que esperaba. Duda un momento y pulsa el botón de play.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «y pesa más de lo que esperaba», la grabadora (tacto).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
