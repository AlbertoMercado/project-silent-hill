---
id: cap4/lago
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (lago, cheshire, fase, pasos), cordura, afinidad]
escribe_estado: [en el enlace «Beber»: cordura +1, c4 (lago, pasos)]
salidas: [Campo Abierto, Fachada, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Lago». Decisiones: D4-16, D4-22, D4-23 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Un pequeño lago de agua quieta donde Samantha puede tomarse un respiro y beber.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- Agua quieta, un respiro.
- Enlace «Beber» si `lago` es sin_beber y no hay persecución: cordura +1 (hasta 4) y `lago` bebido, en el enlace; en la cuenta gasta un paso y muestra su indicio; si es el cuarto, termina con un enlace a `Ataque`.
- **Con Cheshire:** `_frag/cap4/lago/cheshire` (comentario según el tramo). Sin pullita (D4-16).
- **En la cuenta:** además del indicio, `_frag/cap4/lago/reflejo`.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que el agua «diga la verdad» o explique algo (N1, H-02).

## Tono
Calma breve.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Con o sin Cheshire; bebido o no; cuenta y persecución.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
