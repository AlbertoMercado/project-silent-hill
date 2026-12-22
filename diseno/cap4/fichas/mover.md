---
id: cap4/mover
capitulo: 4
estado: implementada
pasaje: _frag/cap4/mover
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha]
lugares: [exterior]
lee_estado: [c4 (lugar, lugares, cheshire, fase, pasos, lago)]
escribe_estado: [c4 (lugar, lugares, aviso, pasos, lago, fase, sombra, cheshire); afinidad −5 (pullita, alcanza); cordura −1 (ataque y persecución)]
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/mover». Decisiones: D4-08, D4-15, D4-22, D4-24, D4-27, D4-30 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Aplica lo que pasa al moverse de una ubicación a otra.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Sin texto visible. Solo se ejecuta dentro de un enlace de camino (regla 4).
- `lugar` pasa al destino. Al salir del lago, `lago` vuelve a sin_beber.
- **Con Cheshire acompañando:** destino sin_visitar o visitada → con_cheshire (llegada nueva: puede haber charla); destino con_cheshire → pullita, afinidad −5, `aviso` pullita; destino pullita → `aviso` pullita sin restar. Excepciones: el lago (nunca pullita, D4-16) y la vuelta de `Papeles` a `Mirador` (D4-15).
- **Sin Cheshire:** destino sin_visitar → visitada.
- **Primer camino que sale de la fachada:** `fase` cuenta, `sombra` a_tiempo; con Cheshire, afinidad −5 y `aviso` alcanza (D4-24), sin pullita ni su −5 aunque el destino sea una repetición con ella (autor, 2026-12-22; D4-36); si `cheshire` es buscando, pasa a se_fue, sin coste ni aviso (autor, 2026-12-21; D4-21).
- **En la cuenta:** `pasos` +1; si llega a 4 y el destino no es la fachada, el enlace va a `Ataque`, con cordura −1 y `sombra` ataque_cheshire o persecucion; sola, `fase` persecucion (D4-26, D4-30). Con la fachada como destino, `pasos` no pasa de 3 (D4-25).
- **En la persecución:** camino que no sube → cordura −1 y `aviso` ataque; que sube → `aviso` huida (D4-27).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Texto visible.
- Cambiar estado fuera del enlace.

## Tono
Sin texto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Sin texto visible (aceptado por el autor, 2026-12-20): lo que cuenta el movimiento lo muestra `_frag/cap4/llegada` en el destino. -->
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
