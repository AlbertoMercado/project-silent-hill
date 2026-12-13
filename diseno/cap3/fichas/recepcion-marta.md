---
id: cap3/recepcion-marta
capitulo: 3
estado: implementada
pasaje: Recepción Marta
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: [$estado's cap3's cuchillo, $estado's cap3's consulta]
escribe_estado: []
salidas: [cap3/marta/opciones]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Recepción Marta». Decisiones: D-12, D-28, D-39 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Al salir de la recepción con la llave, Marta vuelve por el ruido y sorprende a Samantha.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha oye pasos que se acercan; Marta vuelve a su puesto y la sorprende con la llave recién cogida (D-28, D-12).
- La causa visible es el ruido de la vitrina (D-28).
- Marta acorrala a Samantha; al final, las opciones de Marta (`_frag/cap3/marta/opciones`, D-39).
- Solo puede ocurrir una vez (D-12).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- MAR-01, MAR-02: el trato de desprecio, la agarra por la muñeca.

## Prohibido
- Que Marta deje ver que conoce a Samantha desde niña (MAR-06, V-5).
- Decir de dónde volvía Marta (D-28).

## Tono
Tensión súbita.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$estado's cap3's consulta` es cerrada (ya se vieron en la consulta tras el expediente completo): segundo encuentro; Samantha se ve acorralada otra vez (caso 2 o 3). Si no, primer encuentro (caso 1).
- `$estado's cap3's cuchillo` es usado (Samantha la hirió antes en la consulta; solo en el segundo encuentro): Marta lleva el brazo vendado (esquema, D-39) (caso 3).

## Narración
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema y la ficha, aprobado por el autor con cambios (2026-12-03).
Texto plano por casos: la implementación lo traduce a Harlowe. Samantha no saca el cuchillo en esta escena. -->
**Texto común (todos los casos)**

Samantha da un paso hacia la salida de la recepción, con la llave apretada contra el pecho, y se detiene en seco.
Pasos. Firmes, rápidos, cada vez más cerca. Un taconeo seco que no titubea, como si quien camina supiera exactamente adónde va.
No hay tiempo de esconderse. No hay tiempo de nada.
Una silueta blanca llena el umbral. El uniforme planchado, sin una arruga. El moño tirante, con sus mechones blanquecinos. Marta recorre la recepción con la mirada: el candado en el suelo, la hoja de la vitrina entreabierta… y, por último, el puño cerrado de Samantha.

**Caso 1. Primer encuentro (`consulta` no es cerrada)**

(text-colour:red)[Enfermera Marta:] —¿Se puede saber qué haces aquí? —La voz le sale baja, casi tranquila, y es peor que un grito—. Te dije que volvieras a tu habitación.
Avanza hacia ella sin prisa, y Samantha retrocede hasta que la espalda choca contra el mostrador. Marta se planta entre ella y la puerta. La única salida queda a su espalda.

**Caso 2. Segundo encuentro, sin herida (`consulta` es cerrada y `cuchillo` no es usado)**

(text-colour:red)[Enfermera Marta:] —Otra vez tú. —La voz le sale baja, casi tranquila, y es peor que un grito—. No te cansas nunca, ¿verdad? Eres incorregible.
Avanza hacia ella sin prisa, y Samantha retrocede hasta que la espalda choca contra el mostrador. Otra vez esos ojos encima. Otra vez acorralada. Marta se planta entre ella y la puerta, y la única salida queda a su espalda.

**Caso 3. Segundo encuentro, Marta herida (`cuchillo` es usado)**

Lleva el antebrazo envuelto en una venda que asoma bajo la manga del uniforme, con una mancha parda que ha traspasado la gasa. Lo mantiene pegado al cuerpo, un poco apartado, como si todavía le doliera.
(text-colour:red)[Enfermera Marta:] —Tú. —La voz le sale baja, casi tranquila, y es peor que un grito—. Después de lo que me hiciste… ¿y todavía te atreves?
Avanza hacia ella sin prisa, y Samantha retrocede hasta que la espalda choca contra el mostrador. Otra vez esos ojos encima, ahora más fríos que nunca. Otra vez acorralada. Marta se planta entre ella y la puerta, y la única salida queda a su espalda.

**Después, en todos los casos:** las opciones de Marta (`_frag/cap3/marta/opciones`), sin texto propio aquí.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común (todos los casos)**

Samantha da un paso hacia la salida de la recepción, con la llave apretada contra el pecho, los dientes del metal clavados en la palma, y se detiene en seco.
Pasos. Firmes, rápidos, cada vez más cerca. Un taconeo seco que no titubea, como si quien camina supiera exactamente adónde va.
No hay tiempo de esconderse. No hay tiempo de nada.
Una silueta blanca llena el umbral. Con ella llega el olor a desinfectante. El uniforme planchado, sin una arruga. El moño tirante, con sus mechones blanquecinos. Marta recorre la recepción con la mirada: el candado en el suelo, la hoja de la vitrina entreabierta… y, por último, el puño cerrado de Samantha.

**Caso 1. Primer encuentro (`consulta` no es cerrada)**

(text-colour:red)[Enfermera Marta:] —¿Se puede saber qué haces aquí? —La voz le sale baja, casi tranquila, y es peor que un grito—. Te dije que volvieras a tu habitación.
Avanza hacia ella sin prisa, y Samantha retrocede hasta que la espalda choca contra el mostrador. El canto se le clava en los riñones. Marta se planta entre ella y la puerta. La única salida queda a su espalda.

**Caso 2. Segundo encuentro, sin herida (`consulta` es cerrada y `cuchillo` no es usado)**

(text-colour:red)[Enfermera Marta:] —Otra vez tú. —La voz le sale baja, casi tranquila, y es peor que un grito—. No te cansas nunca, ¿verdad? Eres incorregible.
Avanza hacia ella sin prisa, y Samantha retrocede hasta que la espalda choca contra el mostrador. El canto se le clava en los riñones. Otra vez esos ojos encima. Otra vez acorralada. Marta se planta entre ella y la puerta, y la única salida queda a su espalda.

**Caso 3. Segundo encuentro, Marta herida (`cuchillo` es usado)**

Lleva el antebrazo envuelto en una venda que asoma bajo la manga del uniforme, con una mancha parda que ha traspasado la gasa. Lo mantiene pegado al cuerpo, un poco apartado, como si todavía le doliera.
(text-colour:red)[Enfermera Marta:] —Tú. —La voz le sale baja, casi tranquila, y es peor que un grito—. Después de lo que me hiciste… ¿y todavía te atreves?
Avanza hacia ella sin prisa, y Samantha retrocede hasta que la espalda choca contra el mostrador. El canto se le clava en los riñones. Otra vez esos ojos encima, ahora más fríos que nunca. Otra vez acorralada. Marta se planta entre ella y la puerta, y la única salida queda a su espalda.

**Después, en todos los casos:** las opciones de Marta (`_frag/cap3/marta/opciones`), sin texto propio aquí.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Texto común: «los dientes del metal clavados en la palma» (tacto de la llave).
- Texto común: «Con ella llega el olor a desinfectante» (olor; HOS-05; no describe a Marta).
- Casos 1, 2 y 3: «El canto se le clava en los riñones» (tacto; la misma frase en los tres casos, tras «choca contra el mostrador»).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
