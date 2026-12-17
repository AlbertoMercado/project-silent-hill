---
id: cap4/inicio
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [$estado's registro (salida_cap3)]
escribe_estado: [c4 e inventario (guarda, con _frag/cap4/estado_inicial); afinidad +5 si salió por el patio (guarda)]
salidas: [Campo Abierto, Valla Rota, Fuera de Blackwood]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Inicio». Decisiones: D4-04, D4-06, D4-10 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha está fuera de Blackwood por primera vez, al anochecer y con niebla, en el sitio por el que salió.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Etiqueta `primera-escena`. Solo se ve una vez; con guarda de primera vez muestra `_frag/cap4/estado_inicial`.
- **Salió por la puerta** (`salida_cap3` puerta): Samantha ante la puerta principal de Blackwood, por fuera; el hospital a la espalda; el anochecer y la niebla.
- **Salió por el patio** (`salida_cap3` patio): en la valla rota, Cheshire junto a ella respira hondo y le dice, sonriendo, que ahora solo hay que seguir adelante; se va corriendo entre risas y la deja sola. Afinidad **+5** (guarda de primera vez).
- Termina con los caminos de la ubicación de partida (`_datos/cap4/caminos/fuera` o `/valla` y `_frag/cap4/caminos`).
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que Cheshire diga adónde va o qué busca.

## Tono
Alivio frágil de estar fuera, que se enfría con la niebla.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
`salida_cap3`: puerta o patio (dos textos de llegada).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
