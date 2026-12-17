---
id: cap4/valla-rota
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (cheshire, valla, dibujo, lugares, fase), inventario]
escribe_estado: [c4's cheshire, c4's valla, afinidad −5 (guarda); en el enlace: inventario y c4's dibujo]
salidas: [Campo Abierto, Fuera de Blackwood, Valla Dibujo, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Valla Rota». Decisiones: D4-10, D4-11 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La valla rota por la que se sale del patio; puede estar Cheshire, o el dibujo caído.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Cheshire en la valla** (`cheshire` en_valla, guarda de primera vez): se sorprende, pregunta por dónde ha salido, con cara de fastidio dice que lo importante es que esté fuera y se va corriendo, «hay que seguir adelante». Afinidad **−5**; `cheshire` adelante, `valla` llegada.
- **El dibujo:** si `dibujo` es en_valla, Cheshire no está y (`valla` es sin_encuentro o ya la vio buscando en el campo), Samantha ve un papel doblado en la hierba: enlace «Recoger el papel» → `Valla Dibujo` (inventario «Dibujo», `dibujo` encontrado, en el enlace).
- No se explica cómo llegó el dibujo (D4-11).
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que Cheshire diga qué ha perdido.

## Tono
Tenso con Cheshire; neutro sola.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Cheshire en la valla o no; con el dibujo visible o no; primera visita o repetida.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
