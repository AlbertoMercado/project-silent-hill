---
id: cap4/papeles
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [$estado's verdad, c4 (papeles, cheshire, fase)]
escribe_estado: [$lectura (lector, en el enlace)]
salidas: [Mirador, Papeles Lectura, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Papeles». Decisiones: D4-17, D4-18 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Ladera abajo, papeles tirados entre los arbustos; entre ellos, un documento de la Verdad.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- Papeles tirados, húmedos, entre los arbustos.
- Con `$estado's verdad` 0: un expediente tirado entre los demás; enlace «Abrir el expediente» (`_frag/verdad/enlace_abrir`, destino `Papeles Lectura`).
- Con `$estado's verdad` 1: una especie de grabadora entre los papeles; enlace «Inspeccionar la grabadora» (mismo lector).
- Con `papeles` leidos: ya no hay nada que leer (D4-18).
- En la persecución no se lee: solo caminos.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Adelantar el contenido del fragmento.

## Tono
Curiosidad y aprensión.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Verdad 0 o 1; `papeles` sin_leer o leidos; con o sin Cheshire; cuenta y persecución.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
