---
id: cap3/cafeteria
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, justin]
lugares: [hospital]
lee_estado: [$estado's cap3 (cafeteria, cola), $estado's inventario (Dibujo)]
escribe_estado: [$estado's cap3's cafeteria (guarda); $estado's cap3's consulta (enlace)]
salidas: [cap3/cafeteria/mesa, cap3/cafeteria/cola, cap3/hall]
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Cafetería». Decisiones: D-20, D-36; HOS-06, M-14 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha entra en una cafetería extrañamente llena y cruza la mirada con un chico de sudadera negra que desaparece.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- La cafetería está extrañamente llena de gente, pero Samantha no consigue fijarse en el rostro de nadie (esquema, M-14).
- Mesas y una barra de autoservicio: la gente hace cola con bandejas y recoge productos hasta la cajera (esquema, HOS-06).
- Al fondo, en una mesa, un chico joven con sudadera negra escribe o dibuja, concentrado (JUS-01).
- El chico nota su mirada y alza la vista; Samantha se sonroja y aparta la mirada; avergonzada, vuelve a mirar y la mesa está vacía (esquema, JUS-01).
- Opciones: acercarse a la mesa (mientras no tenga el dibujo), hacer cola (mientras no la haya hecho) y volver al hall (D-20). Volver marca la vuelta de sala (D-36).
- La primera visita se marca con guarda (D-34).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- M-14: figurantes que forman parte del lugar.

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Rostros de los figurantes que no le hablan (M-14).
- Explicar las incoherencias del lugar o de las heridas (M-07)

## Tono
Extrañeza; un instante de rubor adolescente en medio de lo raro.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Segunda visita y siguientes: la cafetería sigue ajena a todo; la gente va de un lado a otro entre mesas, compra comida y la consume sin prestar atención a nada más (esquema).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

