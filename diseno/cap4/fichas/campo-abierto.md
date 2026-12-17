---
id: cap4/campo-abierto
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (cheshire, discusion, dibujo, lugares, fase), inventario]
escribe_estado: [c4's cheshire = buscando (guarda)]
salidas: [Fuera de Blackwood, Valla Rota, Mirador, Lago, Campo Cheshire, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Campo Abierto». Decisiones: D4-12, D4-13 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Un campo abierto en el centro de la isla, donde Cheshire busca algo con ansiedad.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Cheshire buscando** (si no acompaña ni se fue): se toca los bolsillos, rebusca, ansiosa: «¿Dónde está? ¿Dónde está? No puedo haberlo perdido… eso no…» (borrador, «Sin el dibujo»). Guarda de primera vez: `cheshire` buscando.
- Opción «Acercarse a Cheshire» → `Campo Cheshire` si lleva el dibujo o aún no ha discutido (D4-12).
- Desde aquí se ve hacia dónde sube el terreno (el mirador) y el sendero del lago.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que Cheshire diga qué busca (H-16 se siembra sin explicar).

## Tono
Inquietud; Cheshire fuera de su papel habitual.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Cheshire buscando, acompañando o ida; primera visita o repetida; cuenta y persecución.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
