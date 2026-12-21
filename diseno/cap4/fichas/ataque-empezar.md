---
id: cap4/ataque-empezar
capitulo: 4
estado: implementada
pasaje: _frag/cap4/ataque/empezar
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha]
lugares: [exterior]
lee_estado: [c4's cheshire]
escribe_estado: [c4 (sombra, fase); cordura −1]
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-188, 2026-12-21). Pasaje: «_frag/cap4/ataque/empezar». Decisiones: D4-26, D4-30, D4-38 (diseno/cap4/diseno.md).
Lo escribió la implementación (T-190) antes que esta ficha; la ficha recoge lo que ya hace. Lugar: exterior (bible/lugares/exterior.md).
Siguiente paso: preparacion-pasaje («Narración»: sin texto visible). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Aplica el ataque de la mujer en el paso 4 de la cuenta.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Sin texto visible. Solo se ejecuta dentro del enlace que lleva a `Ataque` (D-05: `Ataque` se ve entero con la cordura nueva): el de un camino (`_frag/cap4/mover`) o «Continuar» de `_frag/cap4/indicio`.
- `sombra`: ataque_cheshire si Cheshire acompaña; si no, persecucion, y `fase` persecucion (D4-26).
- Cordura −1 siempre (D4-26), con `_frag/cordura/cambiar`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
Ninguno.

## Prohibido
- Texto visible.
- Cambiar estado fuera del enlace.

## Tono
Sin texto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Aceptado por el autor (2026-12-21, T-192). Fragmento de código: sin texto propio. -->
Sin texto visible.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Sin texto visible.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
