---
id: cap4/estado-inicial
capitulo: 4
estado: implementada
pasaje: _frag/cap4/estado_inicial
aprobacion: 2026-12-21
tipo: fragmento
personajes: [samantha]
lugares: []
lee_estado: [$estado's registro (salida_cap3, escalera_cap3, dibujo, cuchillo)]
escribe_estado: [$estado's cap4 (todas las claves), $estado's inventario]
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «_frag/cap4/estado_inicial». Decisiones: D4-04, D4-05, D4-06, D4-29 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Sin lugar.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Crea el estado del capítulo y el inventario a partir del código de entrada.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Sin texto visible.
- Crea `$estado's cap4` con todas las claves de D4-29 y sus valores al empezar.
- `cheshire`: en_valla si `salida_cap3` es puerta y `escalera_cap3` es visitada; si no, adelante. `escalera_cap3` desconocido cuenta como sin_visitar (D4-05).
- `valla`: inicio si salió por el patio; si no, sin_encuentro. `lugar` y la ubicación de partida en `lugares`: fuera o valla, visitada.
- `dibujo`: desde_cap3 si el registro dice si; si no, en_valla.
- Inventario: «Cuchillo» si `cuchillo` es guardado o usado; «Dibujo» si `dibujo` es si (D4-06).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Texto visible.
- Tocar la cordura o la afinidad (las pone `_frag/codigo/aplicar`).

## Tono
Sin texto.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Sin texto visible (aceptado por el autor, 2026-12-20). -->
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
