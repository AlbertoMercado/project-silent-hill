---
id: cap3/aseos
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2 (herida, cuchillo), $estado's inventario, $estado's cap3's aseos]
escribe_estado: [$estado's cap3's aseos, cordura +1 (guarda); $estado's cap3's consulta (enlace)]
salidas: [_frag/cordura/cambiar, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Aseos». Decisiones: D-30, D-33, D-36; HOS-07, M-15 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha entra en los aseos para tomar aire, se echa agua en la cara y se recupera un poco.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha toma aire y se echa agua en la cara (esquema).
- La cordura sube +1, sin pasar de 4, con guarda de primera vez (esquema, D-36).
- El espejo es normal: sin grietas, vaho raro ni deformaciones; solo muestra lo que dice esta ficha y su cara cansada (D-30, HOS-07).
- Solo se visita una vez (esquema).
- El enlace «Volver al hall» marca la vuelta de sala (D-36).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Aseos» y sus cuatro variantes del `.twee`, sin el espejo rajado.

## Prohibido
- El espejo «rajado en una esquina» del `.twee` (D-30).
- Que la herida del antebrazo apunte al corte de la infancia (V-5).
- Explicar las incoherencias del lugar o de las heridas (M-07)

## Tono
Respiro, con inquietud por lo que ve en su cuerpo.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `herida` del cap. 2 es si (BLOOD, REJECT): en el espejo ve un pequeño arañazo en la cara, se pregunta qué demonios le pasaba a aquella mujer y se limpia la herida (esquema).
- Cuchillo del cap. 2 `utilizado` o `entregado` (KNIFE, HOPE): mientras se lava las manos ve una herida reciente en el antebrazo (M-15, SAM-13), que la confunde: ¿cómo y cuándo se la hizo? (esquema).
- Además, si lleva el cuchillo y lo usó en el cap. 2 (`utilizado`, KNIFE): ve la mancha de sangre del filo y lo limpia con culpa (esquema).
- Ninguna de las anteriores (también UNKNOWN, D-33): un pasaje de reflexión en el que trata de poner algunas ideas en su sitio (esquema).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- DUDA (esquema): si los aseos reaccionan también a herir a Marta en el cap. 3, cuando Samantha la hirió antes de ir a los aseos. Opciones: (a) no, solo leen el cap. 2, como dice el esquema; (b) sí: la herida reflejada de Marta y la sangre en el filo.
