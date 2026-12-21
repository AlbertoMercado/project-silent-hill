---
id: cap4/papeles-cierre
capitulo: 4
estado: implementada
pasaje: Papeles Cierre
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha]
lugares: [exterior]
lee_estado: [$lectura, $estado's registro (cuchillo, cuchillo_cap2), c4 (cheshire, pasos)]
escribe_estado: []
salidas: [Mirador, Papeles Lectura, Ataque]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Papeles Cierre». Decisiones: D4-18, D4-19, D4-30 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha deja el documento: si lo leyó entero, la reacción del fragmento; si no, lo deja a medias.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- **Completa:** define `_brazos` (marcados si `cuchillo_cap2` es utilizado o entregado, o `cuchillo` es usado o perdido; si no, limpios) y `_cheshire` (presente si Cheshire acompaña), y muestra `_frag/verdad/reaccion` (D4-19).
- **A medias:** lo deja; enlace para volver a abrirlo (empieza en la página 1).
- Termina con los caminos de los papeles; si el cierre fue el paso 4 de la cuenta, el único enlace lleva a `Ataque`, después de la reacción (D4-22, D4-30).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar la reacción.

## Tono
Conmoción contenida.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Completa o a medias; cuenta agotada o no.

## Narración
<!-- Borrador de la IA (regla «Huecos», T-182), aceptado por el autor (2026-12-20), sobre el cierre a medias del cap. 3 (`Expediente Incompleto`, consulta.twee). Con la lectura completa no hay texto propio: la reacción común del fragmento (`_frag/verdad/reaccion`, docs/VERDAD.md).
El enlace para volver a abrir, los caminos y, en la cuenta agotada, el enlace a `Ataque` no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**A medias, el expediente (fragmento 1):**
La respiración de Samantha se vuelve agitada. Cierra la carpeta de golpe y la deja caer entre los demás papeles. No puede seguir. Ahora no.
**A medias, la grabadora (fragmento 2):**
Samantha pulsa el botón y la cinta se detiene con un clic. Se queda mirando la grabadora, con la respiración agitada, y la deja otra vez en la hierba. No puede seguir escuchando. Ahora no.
**Completa:** sin texto propio (la reacción común).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**A medias, el expediente (fragmento 1):**
La respiración de Samantha se vuelve agitada. Cierra la carpeta de golpe, con un chasquido de cartón mojado, y la deja caer entre los demás papeles. No puede seguir. Ahora no.
**A medias, la grabadora (fragmento 2):**
Samantha pulsa el botón y la cinta se detiene con un clic. El siseo se corta en seco. Se queda mirando la grabadora, con la respiración agitada, y la deja otra vez en la hierba. No puede seguir escuchando. Ahora no.
**Completa:** sin texto propio (la reacción común).

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «con un chasquido de cartón mojado», la carpeta (sonido; los papeles húmedos).
- «El siseo se corta en seco» (sonido; el siseo de la cinta del fragmento 2).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
