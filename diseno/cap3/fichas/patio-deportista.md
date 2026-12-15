---
id: cap3/patio/deportista
capitulo: 3
estado: implementada
pasaje: Patio Deportista
aprobacion: 2026-12-13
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
<!-- Borrador desde el esquema y DER-01 (T-060): el .twee no tiene texto. «Maldita sea» por «maldice» (la obra no usa palabrotas). Sin nombre ni descripción física (DER-03); obsesión y agotamiento, no amenaza (DER-02, N8). Aprobado por el autor tal cual (2026-12-09).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha se acerca despacio, con precaución, sin apartar la vista del chico. Nadie más parece haberse dado cuenta de la caída.
Él sigue en el suelo, a cuatro patas, con la cabeza colgando entre los hombros. Respira a bocanadas, con un silbido ronco que le sale del pecho. Tiene las palmas raspadas contra el cemento, y el sudor le gotea de la frente y se pierde en el suelo gris.

(text-colour:yellow)[Samantha:] —¿Estás bien? —pregunta Samantha, en voz baja.

Él no parece oírla. Golpea el suelo con el puño, una vez, sin fuerza.

(text-colour:green)[Deportista:] —Maldita sea… —jadea—. Otra vez… No es suficiente… Tengo que mejorar el rendimiento… Tengo que mejorar…

Repite las palabras entre dientes, como una letanía, mientras intenta incorporarse y los brazos le tiemblan. Samantha se detiene a un paso de él, sin saber muy bien qué hacer.

**Enlaces**
- «Ofrecerle el sándwich»: solo si «Sándwich» está en el inventario. Lo saca del inventario, pasa `deportista` a sandwich y va a `Patio Sándwich`.
- «Ayudarle a levantarse»: pasa `deportista` a levantado y va a `Patio Levantarse`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se acerca despacio, con precaución, sin apartar la vista del chico. Nadie más parece haberse dado cuenta de la caída.
Él sigue en el suelo, a cuatro patas, con la cabeza colgando entre los hombros. Respira a bocanadas, con un silbido ronco que le sale del pecho. Huele a sudor. Tiene las palmas raspadas contra el cemento, y el sudor le gotea de la frente y se pierde en el suelo gris.

(text-colour:yellow)[Samantha:] —¿Estás bien? —pregunta Samantha, en voz baja.

Él no parece oírla. Golpea el suelo con el puño, una vez, sin fuerza.

(text-colour:green)[Deportista:] —Maldita sea… —jadea—. Otra vez… No es suficiente… Tengo que mejorar el rendimiento… Tengo que mejorar…

Repite las palabras entre dientes, como una letanía, mientras intenta incorporarse y los brazos le tiemblan. Samantha se detiene a un paso de él, sin saber muy bien qué hacer.

**Enlaces**
- «Ofrecerle el sándwich»: solo si «Sándwich» está en el inventario. Lo saca del inventario, pasa `deportista` a sandwich y va a `Patio Sándwich`.
- «Ayudarle a levantarse»: pasa `deportista` a levantado y va a `Patio Levantarse`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Huele a sudor» (olor; el sudor ya estaba en la frase siguiente).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
