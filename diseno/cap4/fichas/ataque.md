---
id: cap4/ataque
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire, mujer]
lugares: []
lee_estado: [c4 (cheshire, lugar)]
escribe_estado: []
salidas: [Huida Cheshire, Fuera de Blackwood, Valla Rota, Campo Abierto, Mirador, Papeles, Lago, Fachada]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Ataque». Decisiones: D4-26, D4-27 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
La mujer de la planta 3 alcanza a Samantha y la ataca.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La mujer la alcanza y la ataca (MUJ-01, MUJ-02). El −1 de cordura ya está aplicado (en el enlace, D-05).
- **Con Cheshire:** después del ataque, Cheshire se tira contra la mujer, casi bufando (el bufido de la charla 3), y le pide a Samantha que corra. La mujer se enfurece con ella: «¡Tú!», «¡Fuera!». Tras una trifulca, Cheshire tira de Samantha: «¡Vamos, corre!». Enlace → `Huida Cheshire`.
- **Sola:** se la quita de encima y huye gritando «¡Déjame en paz!». Empieza la persecución: caminos de `c4's lugar` en persecución.
- Sin el cuchillo: no hay opción de usarlo.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Gritos de la mujer a Cheshire que insinúen que las dos son Samantha («ladrona», «devuélveme mi cara») (MUJ-05, CHE-09).
- Detalle gráfico (N8).
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).

## Tono
Terror; con Cheshire, caos y una pizca de valentía felina.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Con Cheshire o sola.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
