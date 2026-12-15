---
id: cap3/expediente/completo
capitulo: 3
estado: implementada
pasaje: Expediente Completo
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, marta]
lugares: [hospital]
lee_estado: [$estado's cap3's cuchillo, $estado's heredado's cap2's cuchillo, $estado's inventario (Llave)]
escribe_estado: []
salidas: [_frag/verdad/reaccion, cap3/marta/opciones]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Expediente Completo». Decisiones: V-3, V-4, D-15, D-39, D-44 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha termina de leer su expediente, se mira los brazos, y Marta la descubre.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha acaba de leer su expediente completo (V-3).
- Muestra la reacción del fragmento 1 (`_frag/verdad/reaccion`, común: los brazos y las cicatrices o la piel limpia, V-4; ficha `diseno/verdad/fragmento-1-reaccion.md`); no se escribe aquí.
- Antes de mostrar la reacción define la temporal `_brazos` (T-049, DUDA-1 a): `"marcados"` si el cuchillo del cap. 2 es `utilizado` o `entregado` o `$estado's cap3's cuchillo` es `usado` o `perdido` (D-15, SAM-14); si no, `"limpios"`.
- La enfermera Marta aparece y la descubre (esquema, V-3).
- Al final, las opciones de Marta (`_frag/cap3/marta/opciones`, D-39).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Expediente Completo» del `.twee`, sin la frase «Temblando, baja la mirada hacia sus brazos… páginas del expediente.» ni «Cicatriz» o «Sin Cicatriz»: van en la reacción común (T-049).

## Prohibido
- Que Marta deje ver que conoce a Samantha desde niña (MAR-06, V-5).
- Repetir el texto de la reacción común.

## Tono
Conmoción y, de golpe, peligro.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$estado's inventario` contiene «Llave» (ya se vieron en la recepción al cogerla, D-12): segundo encuentro, «Otra vez tú» (caso 2 o 3). Si no, primer encuentro (caso 1). Decidido por el autor (2026-12-05, T-060), como en `Recepción Marta` (T-082).
- `$estado's cap3's cuchillo` es usado (la hirió antes en la recepción; solo en el segundo encuentro): Marta lleva el brazo vendado (esquema, D-39) (caso 3).

## Narración
<!-- Texto del autor (T-060): base, «Expediente Completo» del .twee, sin la frase de mirarse los brazos ni Cicatriz / Sin Cicatriz (van en la reacción común, T-049); erratas corregidas («entrecortada», «Allí está»), en presente, «la sala gira» y «la arranca de su trance». Casos 2 y 3: borrador desde el caso 1 y `Recepción Marta`, aprobado por el autor tal cual (2026-12-05).
Texto plano por casos: la implementación lo traduce a Harlowe (el diálogo de Marta, con el formato que use el capítulo). -->
**Texto común, antes de la reacción (todos los casos)**
Las hojas caen de sus manos y se esparcen como un abanico roto por el suelo. El eco del papel contra las baldosas le parece atronador.
Samantha respira de manera entrecortada, cada inhalación más rápida que la anterior. La sala gira a su alrededor como si las palabras que acaba de leer se hubieran tatuado en las paredes.
¿De verdad había pasado todo aquello?
¿Son suyos esos recuerdos?
¿Por qué no logra situarlos en su propia vida?
**Reacción común** (`_frag/verdad/reaccion`; ficha `diseno/verdad/fragmento-1-reaccion.md`, no se escribe aquí). Antes, `_brazos` es "marcados" si el cuchillo del cap. 2 es utilizado o entregado o `$estado's cap3's cuchillo` es usado o perdido; si no, "limpios".
**Texto común, después de la reacción (todos los casos)**
Un golpe seco la arranca de su trance.
La puerta se abre.
Samantha levanta la cabeza.
**Caso 1. Primer encuentro (no tiene la «Llave»)**
Allí está Marta. En el umbral, con los brazos en jarras y los ojos entrecerrados como cuchillas de hielo.

(text-colour:red)[Enfermera Marta:] —¡Tú! —Su voz retumba en la estancia como un látigo—. ¿Qué demonios estás haciendo aquí?

Avanza un paso, y su silueta proyecta una sombra sobre el suelo.

(text-colour:red)[Enfermera Marta:] —Primero te haces la remolona para entrar con el doctor, y ahora te cuelas en su consulta como una ladrona. ¡Eres de lo que no hay…!

Da otro paso, más rápido esta vez.

(text-colour:red)[Enfermera Marta:] —Ven conmigo. Ahora mismo.

**Caso 2. Segundo encuentro, sin herida (tiene la «Llave» y `cuchillo` no es usado)**
Allí está Marta. En el umbral, con los brazos en jarras y los ojos entrecerrados como cuchillas de hielo.

(text-colour:red)[Enfermera Marta:] —Otra vez tú. —Su voz retumba en la estancia como un látigo—. No te bastó con la recepción, ¿verdad? Ahora te cuelas en la consulta del doctor como una ladrona. ¡Eres incorregible!

Avanza un paso, y su silueta proyecta una sombra sobre el suelo.

(text-colour:red)[Enfermera Marta:] —Esta vez no te me escapas. Ven conmigo. Ahora mismo.

Da otro paso, más rápido esta vez.
**Caso 3. Segundo encuentro, Marta herida (`cuchillo` es usado)**
Allí está Marta. En el umbral, con el antebrazo envuelto en una venda que asoma bajo la manga del uniforme, pegado al cuerpo. La otra mano, cerrada en un puño. Los ojos entrecerrados como cuchillas de hielo.

(text-colour:red)[Enfermera Marta:] —Tú. —Su voz retumba en la estancia como un látigo—. Después de lo que me hiciste… ¿y todavía te atreves a colarte en la consulta del doctor?

Avanza un paso, y su silueta proyecta una sombra sobre el suelo.

(text-colour:red)[Enfermera Marta:] —Esta vez no te me escapas. Ven conmigo. Ahora mismo.

Da otro paso, más rápido esta vez.
**Texto común, al final (todos los casos)**
El corazón de Samantha estalla en su pecho. La enfermera avanza con decisión, cada taconeo más cercano, más violento.

**Enlaces**
- Las opciones de Marta (`_frag/cap3/marta/opciones`, D-39).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común, antes de la reacción (todos los casos)**
Las hojas caen de sus manos y se esparcen como un abanico roto por el suelo. El eco del papel contra las baldosas le parece atronador.
Samantha respira de manera entrecortada, cada inhalación más rápida que la anterior. Le sudan las palmas. La sala gira a su alrededor como si las palabras que acaba de leer se hubieran tatuado en las paredes.
¿De verdad había pasado todo aquello?
¿Son suyos esos recuerdos?
¿Por qué no logra situarlos en su propia vida?
**Reacción común** (`_frag/verdad/reaccion`; ficha `diseno/verdad/fragmento-1-reaccion.md`, no se escribe aquí). Antes, `_brazos` es "marcados" si el cuchillo del cap. 2 es utilizado o entregado o `$estado's cap3's cuchillo` es usado o perdido; si no, "limpios".
**Texto común, después de la reacción (todos los casos)**
Un golpe seco la arranca de su trance.
La puerta se abre.
Samantha levanta la cabeza.
**Caso 1. Primer encuentro (no tiene la «Llave»)**
Allí está Marta. En el umbral, con los brazos en jarras y los ojos entrecerrados como cuchillas de hielo.

(text-colour:red)[Enfermera Marta:] —¡Tú! —Su voz retumba en la estancia como un látigo—. ¿Qué demonios estás haciendo aquí?

Avanza un paso, y su silueta proyecta una sombra sobre el suelo.

(text-colour:red)[Enfermera Marta:] —Primero te haces la remolona para entrar con el doctor, y ahora te cuelas en su consulta como una ladrona. ¡Eres de lo que no hay…!

Da otro paso, más rápido esta vez.

(text-colour:red)[Enfermera Marta:] —Ven conmigo. Ahora mismo.

**Caso 2. Segundo encuentro, sin herida (tiene la «Llave» y `cuchillo` no es usado)**
Allí está Marta. En el umbral, con los brazos en jarras y los ojos entrecerrados como cuchillas de hielo.

(text-colour:red)[Enfermera Marta:] —Otra vez tú. —Su voz retumba en la estancia como un látigo—. No te bastó con la recepción, ¿verdad? Ahora te cuelas en la consulta del doctor como una ladrona. ¡Eres incorregible!

Avanza un paso, y su silueta proyecta una sombra sobre el suelo.

(text-colour:red)[Enfermera Marta:] —Esta vez no te me escapas. Ven conmigo. Ahora mismo.

Da otro paso, más rápido esta vez.
**Caso 3. Segundo encuentro, Marta herida (`cuchillo` es usado)**
Allí está Marta. En el umbral, con el antebrazo envuelto en una venda que asoma bajo la manga del uniforme, pegado al cuerpo. La otra mano, cerrada en un puño. Los ojos entrecerrados como cuchillas de hielo.

(text-colour:red)[Enfermera Marta:] —Tú. —Su voz retumba en la estancia como un látigo—. Después de lo que me hiciste… ¿y todavía te atreves a colarte en la consulta del doctor?

Avanza un paso, y su silueta proyecta una sombra sobre el suelo.

(text-colour:red)[Enfermera Marta:] —Esta vez no te me escapas. Ven conmigo. Ahora mismo.

Da otro paso, más rápido esta vez.
**Texto común, al final (todos los casos)**
El corazón de Samantha estalla en su pecho. La enfermera avanza con decisión, cada taconeo más cercano, más violento. Las hojas del suelo crujen bajo sus zapatos.

**Enlaces**
- Las opciones de Marta (`_frag/cap3/marta/opciones`, D-39).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Texto común, antes de la reacción: «Le sudan las palmas» (tacto).
- Texto común, al final: «Las hojas del suelo crujen bajo sus zapatos» (sonido; las hojas caídas del principio, los pasos de Marta).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
