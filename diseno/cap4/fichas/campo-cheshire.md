---
id: cap4/campo-cheshire
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [inventario (Dibujo), c4's discusion]
escribe_estado: [en los enlaces: c4 (discusion, dibujo, cheshire), inventario, afinidad −10, +10 o −20]
salidas: [Campo Dibujo Dado, Campo Dibujo Negado, Fuera de Blackwood, Valla Rota, Mirador, Lago, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Campo Cheshire». Decisiones: D4-12, D4-28 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se acerca a Cheshire: sin el dibujo discuten; con el dibujo, Cheshire lo exige.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- **Sin el dibujo:** pequeña discusión; Samantha le dice que no pierda el tiempo. Afinidad **−10** y `discusion` si, en el enlace que lleva aquí o con guarda. Termina con los caminos del campo; Cheshire sigue buscando.
- **Con el dibujo:** Cheshire lo ve sobresalir del bolsillo y prácticamente exige que se lo dé. Dos enlaces: «Darle el dibujo» (+10, sale del inventario, `dibujo` dado, `cheshire` acompana) → `Campo Dibujo Dado`; «Negarse» (−20, `dibujo` negado, `cheshire` se_fue) → `Campo Dibujo Negado`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Que Cheshire diga por qué lo quiere.
- Que la discusión se repita (D4-12).

## Tono
Tensión; Cheshire desesperada con el dibujo, irascible sin él.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Con o sin el dibujo en el inventario.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
