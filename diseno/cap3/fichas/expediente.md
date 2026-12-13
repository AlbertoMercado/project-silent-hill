---
id: cap3/expediente
capitulo: 3
estado: implementada
pasaje: Expediente
aprobacion: 2026-12-13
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
<!-- Texto del autor (T-060): base, «Expediente» del .twee; el pasaje `Cerrar` desaparece (D-44) y el enlace va directo al pasaje de cierre. Enlace «Cerrar expediente», como el .twee (decidido por el autor el 2026-12-05: opción a, frente a dos textos según si llegó al final o «Cerrar la carpeta»).
Texto plano por casos: la implementación lo traduce a Harlowe. Este pasaje no tiene texto narrativo propio: las páginas son fichas comunes (`diseno/verdad/fragmento-1-pagina-1.md`…`-3.md`) y «← Anterior / Siguiente →» es del lector común. Nota para implementacion: el envoltorio de la navegación (`<div class="nav-libro">` en el .twee) lo pone el capítulo (`docs/VERDAD.md`). -->
**Todas las páginas**

La página actual del expediente (común, `_frag/verdad/pagina`) y, debajo, la navegación común: «← Anterior» (salvo en la página 1) y «Siguiente →» (salvo en la última).

**Enlace «Cerrar expediente»** (en todas las páginas; mismo texto en los dos casos)
- Caso A. En esta lectura llegó a la última página, aunque después retrocediera (`$lectura's completo`): suma la Verdad (`_frag/verdad/completar`), `consulta` pasa a cerrada, afinidad −5 (`_frag/afinidad/cambiar`) y va a `Expediente Completo`.
- Caso B. No llegó a la última página: no cambia nada y va a `Expediente Incompleto`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Todas las páginas**

La página actual del expediente (común, `_frag/verdad/pagina`) y, debajo, la navegación común: «← Anterior» (salvo en la página 1) y «Siguiente →» (salvo en la última).

**Enlace «Cerrar expediente»** (en todas las páginas; mismo texto en los dos casos)
- Caso A. En esta lectura llegó a la última página, aunque después retrocediera (`$lectura's completo`): suma la Verdad (`_frag/verdad/completar`), `consulta` pasa a cerrada, afinidad −5 (`_frag/afinidad/cambiar`) y va a `Expediente Completo`.
- Caso B. No llegó a la última página: no cambia nada y va a `Expediente Incompleto`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
