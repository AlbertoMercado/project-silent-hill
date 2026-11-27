---
id: cap3/habitacion-207
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: hub
personajes: [samantha, cheshire]
lugares: [hab207]
lee_estado: [$estado's cap3 (habitacion_207, escalera)]
escribe_estado: [en los enlaces: $estado's cap3's habitacion_207, cordura +1 (baño), afinidad (puerta)]
salidas: [cap3/207/cama, cap3/207/escritorio, cap3/207/bano, _frag/cordura/cambiar, cap3/207/cheshire, cap3/207/ignorar, _frag/afinidad/cambiar]
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Habitación 207». Decisiones: D-24, D-26, D-40, S-2 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Encerrada de nuevo en la 207, Samantha piensa cómo salir; mientras mira la habitación, Cheshire llama a la puerta.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha vuelve a estar encerrada tras el encuentro con Marta, e introspección: piensa cómo salir ahora (esquema).
- Mini-hub: puede mirar la cama, el escritorio o el baño, que vuelven aquí (D-24, D-40). Ir al baño suma cordura +1 en cada visita (S-2), dentro del enlace.
- Cuando ya ha mirado al menos una de las tres (`habitacion_207` explorada), Cheshire llama a la puerta, y aparecen «Acercarse a la puerta» y «Ignorarla» (D-40).
- Acercarse: afinidad +10 y, si la escalera ya reveló el patio, −10 por el reproche, en el mismo enlace (D-26). Ignorarla: −10.
- La habitación es la de L207-01.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Habitacion 207» del `.twee`.
- L207-01, L207-04.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11)

## Tono
Encierro, cansancio y una llamada inesperada.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Primera vez: la introspección completa; después de mirar algo, texto corto de vuelta con la llamada de Cheshire.
- «El dolor en el brazo» del `.twee` solo si tiene la herida del antebrazo (cap. 2 `utilizado` o `entregado`, o hirió a Marta).

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

