---
id: cap3/cafeteria
capitulo: 3
estado: implementada
pasaje: Cafetería
aprobacion: 2026-12-13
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
<!-- Texto del autor (T-060): sin base en el .twee (pasaje vacío); borrador desde el esquema (línea 54 y 60), JUS-01 y D-20, aprobado tal cual por el autor (2026-12-03).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Primera visita**

Samantha empuja la puerta de la cafetería y el ruido la golpea de frente: el entrechocar de cubiertos, el arrastre de sillas, un murmullo de voces que se pisan unas a otras sin que pueda distinguir una sola palabra.
Está llena. Extrañamente llena. Hay gente en todas las mesas, gente de pie, gente que va y viene con bandejas entre las manos. Samantha recorre la sala con la mirada, pero no consigue fijarla en ningún rostro. Cada vez que lo intenta, la cara se le escurre, como si la mirara de reojo aunque la tenga delante.
Por lo demás, es una cafetería como cualquier otra: mesas alineadas y una barra de autoservicio a un lado. La gente se amontona en fila, coge una bandeja y la va empujando por la barra, recogiendo platos y envases, hasta llegar a la cajera que espera al final para cobrar. Nadie parece reparar en ella.
Sin saber muy bien por qué, su mirada se detiene al fondo de la sala, en una mesa. Hay un chico joven con una sudadera negra, inclinado sobre una hoja. Escribe, o tal vez dibuja. Está tan concentrado que el resto de la sala parece no existir para él. Y, sin embargo, a él sí lo ve con claridad.
Como si hubiera notado algo, el chico alza la vista.
Sus miradas se cruzan.
Samantha siente que las mejillas le arden y aparta los ojos de golpe, hacia cualquier sitio: la barra, el suelo. Al darse cuenta de lo que acaba de hacer, la vergüenza es aún mayor. Toma aire y vuelve a levantar la mirada hacia el fondo.
La mesa está vacía.

**Segunda visita y siguientes**

Samantha vuelve a la cafetería. Nada ha cambiado: el mismo murmullo, el mismo ir y venir de bandejas, la misma fila arrastrándose a lo largo de la barra hasta la cajera. La gente se mueve de un lado a otro entre las mesas, compra comida y se la come sin prestar atención a nada más. La cafetería sigue ajena a todo, también a ella.
Sin poder evitarlo, sus ojos buscan la mesa del fondo.

**Enlaces**
- «Acercarse a la mesa»: solo si no tiene el Dibujo.
- «Hacer cola»: solo si aún no la ha hecho.
- «Volver al hall»: siempre.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Primera visita**

Samantha empuja la puerta de la cafetería y el ruido la golpea de frente: el entrechocar de cubiertos, el arrastre de sillas, un murmullo de voces que se pisan unas a otras sin que pueda distinguir una sola palabra.
Está llena. Extrañamente llena. Hay gente en todas las mesas, gente de pie, gente que va y viene con bandejas entre las manos. Samantha recorre la sala con la mirada, pero no consigue fijarla en ningún rostro. Cada vez que lo intenta, la cara se le escurre, como si la mirara de reojo aunque la tenga delante.
Por lo demás, es una cafetería como cualquier otra: mesas alineadas y una barra de autoservicio a un lado. Huele a café recalentado y a aceite de freír. La gente se amontona en fila, coge una bandeja y la va empujando por la barra, recogiendo platos y envases, hasta llegar a la cajera que espera al final para cobrar. Nadie parece reparar en ella.
Sin saber muy bien por qué, su mirada se detiene al fondo de la sala, en una mesa. Hay un chico joven con una sudadera negra, inclinado sobre una hoja. Escribe, o tal vez dibuja. Está tan concentrado que el resto de la sala parece no existir para él. Y, sin embargo, a él sí lo ve con claridad.
Como si hubiera notado algo, el chico alza la vista.
Sus miradas se cruzan.
Samantha siente que las mejillas le arden y aparta los ojos de golpe, hacia cualquier sitio: la barra, el suelo. Al darse cuenta de lo que acaba de hacer, la vergüenza es aún mayor. Toma aire y vuelve a levantar la mirada hacia el fondo.
La mesa está vacía.

**Segunda visita y siguientes**

Samantha vuelve a la cafetería. Nada ha cambiado: el mismo murmullo, el mismo ir y venir de bandejas, la misma fila arrastrándose a lo largo de la barra hasta la cajera. La gente se mueve de un lado a otro entre las mesas, compra comida y se la come sin prestar atención a nada más. La cafetería sigue ajena a todo, también a ella. Sigue oliendo a café recalentado.
Sin poder evitarlo, sus ojos buscan la mesa del fondo.

**Enlaces**
- «Acercarse a la mesa»: solo si no tiene el Dibujo.
- «Hacer cola»: solo si aún no la ha hecho.
- «Volver al hall»: siempre.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Primera visita: «Huele a café recalentado y a aceite de freír» (olor).
- Vueltas: «Sigue oliendo a café recalentado» (olor; el mismo de la primera visita).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
