---
id: cap3/marta/opciones
capitulo: 3
estado: implementada
pasaje: _frag/cap3/marta/opciones
aprobacion: 2026-12-13
tipo: fragmento
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: [$estado's cap3 (esquive, cuchillo), $estado's inventario (Cuchillo)]
escribe_estado: [en los enlaces: $estado's cap3 (esquive, cuchillo), $estado's inventario, cordura −1, afinidad +10]
salidas: [cap3/marta/huida, cap3/marta/atrapada, cap3/marta/defensa, cap3/marta/desarme, _frag/cordura/cambiar, _frag/afinidad/cambiar]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «_frag/cap3/marta/opciones». Decisiones: D-13, D-14, D-26, D-36, D-39 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Las opciones de Samantha cuando Marta la acorrala.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- «Esquivar a Marta» sale siempre (D-14): con `esquive` disponible pasa a gastado y va a `Marta Huida`; con gastado va a `Marta Atrapada` y resta cordura −1 (esquema, D-36).
- «Defenderse con el cuchillo» solo con «Cuchillo» en el inventario: con `cuchillo` guardado pasa a usado y va a `Marta Defensa`; con usado pasa a perdido, «Cuchillo» sale del inventario, resta cordura −1 y va a `Marta Desarme` (D-13). Las dos suman afinidad +10 (D-26).
- Todos los cambios, dentro del enlace (regla 4).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Texto narrativo: solo enlaces.
- Anunciar si el esquive o el cuchillo van a funcionar.

## Tono
—

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): base, los enlaces de «Cerrar» del .twee; «Defenderse con el cuchillo», como D-39 (decidido por el autor el 2026-12-05, opción a, frente a «Defenderse con cuchillo» del .twee o «Sacar el cuchillo»). Sin texto narrativo propio: lo muestran `Recepción Marta` y `Expediente Completo` al final de su texto.
Texto plano por casos: la implementación lo traduce a Harlowe. Todos los cambios de estado, dentro del enlace (regla 4). -->
**Enlace «Esquivar a Marta»** (sale siempre, D-14; mismo texto aunque vaya a fallar)
- Caso A. `esquive` es disponible: pasa a gastado y va a `Marta Huida`.
- Caso B. `esquive` es gastado: cordura −1 (`_frag/cordura/cambiar`) y va a `Marta Atrapada`.

**Enlace «Defenderse con el cuchillo»** (solo si «Cuchillo» está en el inventario, es decir, con `cuchillo` guardado o usado; con nunca o perdido no sale)
- Caso C. `cuchillo` es guardado: pasa a usado, afinidad +10 (`_frag/afinidad/cambiar`) y va a `Marta Defensa`.
- Caso D. `cuchillo` es usado: pasa a perdido, «Cuchillo» sale del inventario, cordura −1, afinidad +10 y va a `Marta Desarme`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Enlace «Esquivar a Marta»** (sale siempre, D-14; mismo texto aunque vaya a fallar)
- Caso A. `esquive` es disponible: pasa a gastado y va a `Marta Huida`.
- Caso B. `esquive` es gastado: cordura −1 (`_frag/cordura/cambiar`) y va a `Marta Atrapada`.

**Enlace «Defenderse con el cuchillo»** (solo si «Cuchillo» está en el inventario, es decir, con `cuchillo` guardado o usado; con nunca o perdido no sale)
- Caso C. `cuchillo` es guardado: pasa a usado, afinidad +10 (`_frag/afinidad/cambiar`) y va a `Marta Defensa`.
- Caso D. `cuchillo` es usado: pasa a perdido, «Cuchillo» sale del inventario, cordura −1, afinidad +10 y va a `Marta Desarme`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
Ninguno.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
