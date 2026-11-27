---
id: cap3/patio/deportista
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, derek]
lugares: [hospital]
lee_estado: [$estado's inventario (Sándwich)]
escribe_estado: [en los enlaces: $estado's cap3's deportista, $estado's inventario (Sándwich)]
salidas: [cap3/patio/sandwich, cap3/patio/levantarse]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Patio Deportista». Decisiones: D-23, D-43; DER-01 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se acerca con precaución al chico caído, que está agotado.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha se acerca con precaución; el chico está agotado, jadeando al límite, y maldice que necesita mejorar su rendimiento (DER-01).
- Opciones: ofrecerle el sándwich, solo si lo lleva (en el enlace sale del inventario y `deportista` pasa a sandwich), o ayudarle a levantarse (`deportista` levantado) (D-23, D-43).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Presentarlo como un «loco peligroso» (DER-02, N8).

## Tono
Precaución.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

