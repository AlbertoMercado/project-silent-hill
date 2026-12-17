---
id: cap4/recapitulacion
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [cheshire]
lugares: []
lee_estado: [$codigo]
escribe_estado: [$codigo (en el enlace, con _frag/codigo/comprobar)]
salidas: [Comprobación del código]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Recapitulación». Decisiones: D4-31 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire, en la oscuridad, pide la clave para empezar el capítulo 4, como en el capítulo 3.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiquetas `inicio-capitulo`, `pedir-codigo` y `no-hud`.
- Cheshire pide «la clave», rompiendo la cuarta pared (CHE-08), como `Recapitulación` del cap. 3 (D-32). Al reintentar, la variante de segunda petición.
- Un campo de texto y el enlace de enviar, que valida con `_frag/codigo/comprobar` y va a `Comprobación del código` (común).
- El código esperado tiene cuatro piezas: PALABRA_REGISTRO_C_A (M-04). El texto no explica las piezas.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- La base es `Recapitulación` del cap. 3; el autor puede cambiar la referencia al capítulo.

## Prohibido
- Explicar el formato del código o sus piezas.
- Números de cordura o de afinidad en el texto (D-27).

## Tono
Como el cap. 3: Cheshire juguetona, de cara al lector.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Primera petición o reintento, como en el cap. 3 (D-32).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
