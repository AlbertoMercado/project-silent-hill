---
id: cap4/charla
capitulo: 4
estado: implementada
pasaje: _frag/cap4/charla
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (cheshire, charlas, lugares, lugar, fase, pasos)]
escribe_estado: [en el enlace: c4 (charlas, pasos), afinidad +5]
salidas: [Ataque]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/charla». Decisiones: D4-14, D4-22 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La opción de hablar con Cheshire mientras caminan juntas.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Solo si Cheshire acompaña, quedan charlas (`charlas` < 3), la llegada es nueva con ella (`lugares` del lugar es con_cheshire recién puesto) y no se ha hablado ya en esta llegada; no en la persecución.
- Enlace «Hablar con Cheshire»: afinidad +5, `charlas` +1, y muestra `_frag/cap4/charla/1`, `/2` o `/3` por orden.
- En la cuenta gasta un paso y muestra su indicio después del diálogo; si es el cuarto, termina con un enlace a `Ataque` (D4-30).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Que la opción salga en una llegada repetida (Cheshire se impacienta, D4-14).

## Tono
Sin texto propio salvo el del enlace.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Sin texto propio: solo el del enlace (aceptado por el autor, 2026-12-20). Lo que se dice está en `_frag/cap4/charla/1`, `/2` y `/3`.
Texto plano: la implementación lo traduce a Harlowe. -->
**Texto del enlace:** Hablar con Cheshire

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto del enlace:** Hablar con Cheshire

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
