---
id: cap3/expediente
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$lectura]
escribe_estado: [en el enlace de cerrar: $estado's verdad (lector), si completo $estado's cap3's consulta y afinidad −5]
salidas: [_frag/verdad/pagina, _frag/verdad/navegacion, _frag/verdad/completar, cap3/expediente/completo, cap3/expediente/incompleto, _frag/afinidad/cambiar]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Expediente». Decisiones: V-2, V-3, D-17, D-36, D-44 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Pasaje de lectura del expediente: la página actual del fragmento 1 y la navegación.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Muestra la página actual (`_frag/verdad/pagina`) y «anterior / siguiente» (`_frag/verdad/navegacion`). El texto de las páginas, con su contenedor y su cabecera «Página P», es común: fichas `diseno/verdad/fragmento-1-pagina-1.md`…`-3.md` (T-049), no de esta ficha.
- Un enlace para cerrar el expediente: muestra `_frag/verdad/completar` y va a `Expediente Completo` si llegó a la última página en esta lectura, o a `Expediente Incompleto` si no (V-2, D-44).
- Si la lectura fue completa, en ese enlace: `consulta` cerrada y afinidad −5 (V-3, D-36).
- Etiqueta `no-hud`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Texto propio aparte del enlace de cerrar.

## Tono
—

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

