---
id: cap3/estado-inicial
capitulo: 3
estado: implementada
pasaje: _frag/cap3/estado_inicial
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha]
lugares: []
lee_estado: [$estado's heredado's cap2 (cuchillo, cheshire)]
escribe_estado: [$estado's cap3 (todas las claves), $estado's inventario (Cuchillo)]
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/estado_inicial». Decisiones: D-03, D-33, D-34, D-45; M-12 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Fragmento de datos sin texto visible: crea el estado del capítulo y el inventario inicial a partir del eslabón del cap. 2.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Crea `$estado's cap3` con todas las claves de D-34 y su valor inicial.
- `cheshire_hall` es esperando si `$estado's heredado's cap2's cheshire` es `plan`; si no, no (D-07, D-33).
- `cuchillo` es guardado si el cuchillo del cap. 2 es `aceptado` o `utilizado`; si no, nunca. Con guardado, «Cuchillo» entra en `$estado's inventario` (M-12).
- `salida` empieza en dentro y `expedientes` en sin_leer (claves nuevas de T-157; D-34).
- No toca la cordura ni la afinidad: ya las pone `_frag/codigo/aplicar` (D-03, M-08).
- Se muestra una sola vez, con guarda (regla 4).
- Nombres de los objetos en el HUD: «Cuchillo», «Dibujo», «Sándwich», «Acertijo» y «Llave» (D-34, M-12), sin nombre más descriptivo (decidido por el autor, T-060, opción a).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Texto visible.
- Comparar con el valor negativo de una dimensión: siempre con el positivo, para que `desconocido` sea «no ocurrió» (D-33).

## Tono
— (sin texto)

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Aprobado por el autor (T-060). -->
Sin texto visible: fragmento de datos. Crea `$estado's cap3` con los valores iniciales de D-34 y, si `cuchillo` es guardado, añade «Cuchillo» a `$estado's inventario`. Nombres del inventario: «Cuchillo», «Dibujo», «Sándwich», «Acertijo», «Llave».

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Sin texto visible: fragmento de datos. Crea `$estado's cap3` con los valores iniciales de D-34 y, si `cuchillo` es guardado, añade «Cuchillo» a `$estado's inventario`. Nombres del inventario: «Cuchillo», «Dibujo», «Sándwich», «Acertijo», «Llave».

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
