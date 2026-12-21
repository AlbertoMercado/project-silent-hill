---
id: cap4/indicio
capitulo: 4
estado: implementada
pasaje: _frag/cap4/indicio
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (fase, pasos, lugar, cheshire)]
escribe_estado: [en el enlace «Continuar»: c4 (sombra, fase), cordura −1 (con _frag/cap4/ataque/empezar)]
salidas: [Ataque]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-188, 2026-12-21). Pasaje: «_frag/cap4/indicio». Decisiones: D4-23, D4-30, D4-38, D4-39 (diseno/cap4/diseno.md).
Lo escribió la implementación (T-190) antes que esta ficha; la ficha recoge lo que ya hace. Lugar: exterior (bible/lugares/exterior.md).
Siguiente paso: preparacion-pasaje («Narración»: sin texto propio). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Muestra la consecuencia de un paso de la cuenta: el indicio o, en el cuarto, el enlace al ataque.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Sin texto propio. Fuera de la cuenta no pinta nada.
- Con `pasos` 1 a 3: `_frag/cap4/cuenta/1`, `/2` o `/3`; en el lago, además, `_frag/cap4/lago/reflejo` (D4-23).
- Con `pasos` 4 (una interacción agotó la cuenta, D4-22): vacía las opciones de la ubicación y deja solo el enlace «Continuar» (D4-39), que aplica `_frag/cap4/ataque/empezar` y va a `Ataque` (D4-30, D4-38).
- Lo muestran `_frag/cap4/llegada`, `_frag/cap4/charla` y `Papeles Cierre`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
Ninguno.

## Prohibido
- Texto propio: el de los indicios está en sus fragmentos.
- Números o avisos de mecánica.

## Tono
Sin texto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`pasos` 1-3 (indicio) o 4 (enlace al ataque); el lago añade el reflejo.

## Narración
<!-- Aceptado por el autor (2026-12-21, T-192). Fragmento de código: sin texto propio. -->
Sin texto propio: muestra `_frag/cap4/cuenta/1`, `/2` o `/3` (y en el lago `_frag/cap4/lago/reflejo`), o el enlace «Continuar».

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Sin texto propio: muestra `_frag/cap4/cuenta/1`, `/2` o `/3` (y en el lago `_frag/cap4/lago/reflejo`), o el enlace «Continuar».

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
Ninguno.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
