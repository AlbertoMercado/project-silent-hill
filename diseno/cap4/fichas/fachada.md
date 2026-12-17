---
id: cap4/fachada
capitulo: 4
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, cheshire]
lugares: []
lee_estado: [c4 (cheshire, fase, pasos, lugares)]
escribe_estado: [en los enlaces: c4 (fase, sombra) con _frag/cap4/mover]
salidas: [Mansión, Mirador, Lago, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Fachada». Decisiones: D4-21, D4-24, D4-25 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). El exterior aún no está en bible/ (DUDA-9): lugares vacío.
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha llega a la mansión, en lo alto, la única salida, y duda si entrar.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Sola:** se queda pensativa, sin terminar de convencerse de que sea buena idea entrar.
- **Con Cheshire:** Samantha duda («se suponía que buscábamos una salida»); Cheshire responde que al menos no es volver atrás y camina hacia la puerta.
- Enlace «Entrar en la mansión» → `Mansión`, siempre (también en la cuenta).
- Los caminos de vuelta: el primero que se coge pone en marcha la cuenta (D4-21).
- En la cuenta: el indicio del paso (llegar aquí nunca dispara el ataque, D4-25).
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Explicar qué es la mansión.

## Tono
Umbral.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Sola o con Cheshire; primera llegada o en la cuenta; persecución (solo entrar).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
