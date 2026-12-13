---
id: cap3/cafeteria/mesa
capitulo: 3
estado: implementada
pasaje: Cafetería Mesa
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3's cola]
escribe_estado: [$estado's inventario (Dibujo, en el enlace); $estado's cap3's consulta (enlace)]
salidas: [cap3/cafeteria/dibujo, cap3/cafeteria/cola, cap3/hall]
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Cafetería Mesa». Decisiones: D-20, D-22; JUS-01 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se acerca a la mesa del chico, que ya no está, y encuentra una hoja de papel.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- No queda ni rastro del chico (esquema).
- Sobre la mesa queda una hoja de papel que le llama la atención (JUS-01).
- Puede coger la hoja (en el enlace, «Dibujo» entra en el inventario; va a `Cafetería Dibujo`), ir a la barra (mientras no haya hecho la cola; va a `Cafetería Cola`) o salir de la cafetería (va a `Hall` y marca la vuelta de sala, D-36). Decidido por el autor (2026-12-03, T-060); antes: coger la hoja o dejarla (D-20).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Describir ya el dibujo: se ve al cogerla.
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)

## Tono
Curiosidad.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 56) y JUS-01, aprobado tal cual por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha se abre paso entre las mesas hacia el fondo de la sala. Esquiva una bandeja, una silla mal colocada, un codo que se mueve sin que nadie la mire. Nadie se aparta para dejarla pasar, pero tampoco nadie se lo impide.
La mesa está tal como la vio en ese último instante: vacía. No hay ni rastro del chico. Ni la silla apartada, ni una taza a medio terminar, ni el calor de alguien que acaba de levantarse. Es como si nunca hubiera estado allí.
Solo queda una cosa sobre el tablero: una hoja de papel, boca abajo, con una esquina doblada.
Samantha se queda mirándola. Es la hoja sobre la que él estaba inclinado, está segura. Algo en ella le pide que la coja, y algo en ella le dice que no es suya.

**Enlaces**
- «Coger la hoja»: va a `Cafetería Dibujo`; en el enlace, «Dibujo» entra en el inventario.
- «Ir a la barra»: solo si aún no ha hecho la cola; va a `Cafetería Cola`.
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha se abre paso entre las mesas hacia el fondo de la sala. Esquiva una bandeja, una silla mal colocada, un codo que se mueve sin que nadie la mire. Nadie se aparta para dejarla pasar, pero tampoco nadie se lo impide. A su alrededor, el murmullo no baja ni un tono.
La mesa está tal como la vio en ese último instante: vacía. No hay ni rastro del chico. Ni la silla apartada, ni una taza a medio terminar, ni el calor de alguien que acaba de levantarse. Es como si nunca hubiera estado allí.
Solo queda una cosa sobre el tablero: una hoja de papel, boca abajo, con una esquina doblada.
Samantha se queda mirándola. Es la hoja sobre la que él estaba inclinado, está segura. Algo en ella le pide que la coja, y algo en ella le dice que no es suya.

**Enlaces**
- «Coger la hoja»: va a `Cafetería Dibujo`; en el enlace, «Dibujo» entra en el inventario.
- «Ir a la barra»: solo si aún no ha hecho la cola; va a `Cafetería Cola`.
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «A su alrededor, el murmullo no baja ni un tono» (sonido).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
