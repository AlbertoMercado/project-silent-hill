---
id: cap3/cafeteria/cola
capitulo: 3
estado: implementada
pasaje: Cafetería Cola
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, justin]
lugares: [hospital]
lee_estado: [$estado's cap3's cola, $estado's inventario (Dibujo)]
escribe_estado: [$estado's cap3's cola, $estado's inventario (Sándwich) (guarda); $estado's cap3's consulta (enlace)]
salidas: [cap3/cafeteria/mesa, cap3/hall]
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Cafetería Cola». Decisiones: D-20, D-23; JUS-01, SAM-12 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha hace cola, no tiene dinero para pagar un sándwich, y el chico de la sudadera paga por ella y se va triste cuando le pregunta quién es.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Coge una bandeja y avanza por la barra: nada apetecible, la comida tiene aspecto pasado y algún sándwich tiene moho (esquema).
- Le ruge el estómago; solo cuando alguien detrás le mete prisa coge uno al azar (esquema).
- En la caja, la cajera le dice el precio; Samantha se toca los bolsillos y no tiene dinero (esquema, SAM-12).
- Cuando la vergüenza la invade, una voz a su espalda dice que él pagará: es el chico de la mesa, que le sonríe y da un billete a la cajera (esquema, JUS-01).
- Samantha vuelve a sonrojarse y le pregunta: «¿quién eres?». La sonrisa del chico desaparece y da paso a un gesto triste; sin decir nada se ajusta la capucha, que le tapa el pelo y los ojos, y se aleja (esquema, JUS-01).
- La cajera y los clientes vuelven a meterle prisa; Samantha coge el sándwich y lo guarda (esquema).
- Con guarda de primera vez: `cola` hecha y «Sándwich» al inventario (D-34, D-36).
- Salidas: acercarse a la mesa (mientras no tenga el Dibujo; va a `Cafetería Mesa`) o volver al hall (va a `Hall` y marca la vuelta de sala, D-36). Decidido por el autor (2026-12-03, T-060), como en `Cafetería Mesa` y `Cafetería Dibujo`; antes: volver a `Cafetería`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- La cajera es un figurante que le habla directamente: puede tener rostro (M-14).

## Prohibido
- Nombrar a Justin, Valerie o Derek: ningún nombre aparece en el cap. 3 (JUS-02, VAL-04, DER-03)
- Explicar por qué le duele la pregunta (JUS-05, spoiler).
- Que Samantha se coma el sándwich: no se puede (D-23).

## Tono
Vergüenza y ternura breve que acaba en tristeza.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Texto del autor (T-060): sin base en el .twee; borrador desde el esquema (línea 58), JUS-01 y SAM-12, aprobado tal cual por el autor (2026-12-03).
Texto plano: la implementación lo traduce a Harlowe. -->
Samantha coge una bandeja de la pila. Está húmeda y un poco pegajosa, y la sostiene con la punta de los dedos mientras se pone a la cola.
La fila avanza despacio a lo largo de la barra. Samantha va mirando lo que hay detrás del cristal: bandejas de puré con una costra seca por encima, fruta con manchas oscuras, filetes grisáceos que llevan demasiado tiempo bajo la lámpara. Nada parece apetecible. Todo tiene un aspecto pasado, como si llevara allí días esperando a que alguien se decidiera. En la fila de los sándwiches, a uno de ellos le asoma una mancha verdosa de moho entre las rebanadas.
Aun así, el estómago le ruge. No recuerda cuándo comió por última vez.
Se queda parada delante de los sándwiches, dudando, hasta que alguien carraspea detrás de ella. Un empujoncito de bandeja contra su espalda. Prisa. Samantha coge uno al azar, sin mirarlo bien, y sigue avanzando.
Al final de la barra la espera la cajera, una mujer de mediana edad con el pelo recogido en una redecilla y cara de haber visto pasar a demasiada gente. Mira el sándwich, teclea algo en la caja y le dice el precio sin levantar la vista.
Samantha se lleva las manos a los bolsillos del pantalón. Nada. Prueba en el otro. Nada. Ni una moneda, ni un billete. No tiene dinero. Claro que no tiene dinero.
La cajera levanta por fin la mirada y espera. Detrás, la fila espera también. Samantha nota el calor subiéndole por el cuello, las palabras atascadas en la garganta, la bandeja de repente demasiado pesada entre las manos…

(text-colour:#c0803a)[Chico:] —Yo lo pago.

La voz suena a su espalda. Samantha se gira.
Es él. El chico de la mesa del fondo, con su sudadera negra. Le sonríe, y le tiende un billete a la cajera por encima del hombro de Samantha como si fuera lo más normal del mundo.
Samantha vuelve a sentir que las mejillas le arden. Pero esta vez no aparta la mirada. La pregunta se le escapa antes de pensarla:

(text-colour:yellow)[Samantha:] —¿Quién eres?

La sonrisa del chico se apaga. No de golpe, sino poco a poco, como una luz que alguien baja con cuidado, y en su lugar queda un gesto triste. Hondo. Algo que Samantha no sabe leer.
No dice nada. Se ajusta la capucha, que le cubre el pelo y los ojos, se da la vuelta y se aleja entre las mesas.
Samantha se queda mirándolo, confundida, con la boca todavía entreabierta. Quiere decir algo más, ir tras él…

(text-colour:grey)[Cajera:] —¿Lo vas a coger o no? —La cajera le pone el cambio sobre el mostrador. Detrás, alguien resopla. Otro se queja en voz alta.

Samantha agarra el sándwich, lo guarda y se aparta de la fila.
Cuando vuelve a buscarlo con la mirada, el chico ya no está.

**Enlaces**
- «Acercarse a la mesa»: solo si no tiene el Dibujo; va a `Cafetería Mesa`.
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha coge una bandeja de la pila. Está húmeda y un poco pegajosa, y la sostiene con la punta de los dedos mientras se pone a la cola.
La fila avanza despacio a lo largo de la barra. Samantha va mirando lo que hay detrás del cristal: bandejas de puré con una costra seca por encima, fruta con manchas oscuras, filetes grisáceos que llevan demasiado tiempo bajo la lámpara. El cristal de la barra está tibio por el calor de las lámparas. Nada parece apetecible. Todo tiene un aspecto pasado, como si llevara allí días esperando a que alguien se decidiera. En la fila de los sándwiches, a uno de ellos le asoma una mancha verdosa de moho entre las rebanadas.
Aun así, el estómago le ruge. No recuerda cuándo comió por última vez.
Se queda parada delante de los sándwiches, dudando, hasta que alguien carraspea detrás de ella. Un empujoncito de bandeja contra su espalda. Prisa. Samantha coge uno al azar, sin mirarlo bien, y sigue avanzando.
Al final de la barra la espera la cajera, una mujer de mediana edad con el pelo recogido en una redecilla y cara de haber visto pasar a demasiada gente. Mira el sándwich, teclea algo en la caja, que suelta un pitido seco, y le dice el precio sin levantar la vista.
Samantha se lleva las manos a los bolsillos del pantalón. Nada. Prueba en el otro. Nada. Ni una moneda, ni un billete. No tiene dinero. Claro que no tiene dinero.
La cajera levanta por fin la mirada y espera. Detrás, la fila espera también. Samantha nota el calor subiéndole por el cuello, las palabras atascadas en la garganta, la bandeja de repente demasiado pesada entre las manos…

(text-colour:#c0803a)[Chico:] —Yo lo pago.

La voz suena a su espalda. Samantha se gira.
Es él. El chico de la mesa del fondo, con su sudadera negra. Le sonríe, y le tiende un billete a la cajera por encima del hombro de Samantha como si fuera lo más normal del mundo.
Samantha vuelve a sentir que las mejillas le arden. Pero esta vez no aparta la mirada. La pregunta se le escapa antes de pensarla:

(text-colour:yellow)[Samantha:] —¿Quién eres?

La sonrisa del chico se apaga. No de golpe, sino poco a poco, como una luz que alguien baja con cuidado, y en su lugar queda un gesto triste. Hondo. Algo que Samantha no sabe leer.
No dice nada. Se ajusta la capucha, que le cubre el pelo y los ojos, se da la vuelta y se aleja entre las mesas.
Samantha se queda mirándolo, confundida, con la boca todavía entreabierta. Quiere decir algo más, ir tras él…

(text-colour:grey)[Cajera:] —¿Lo vas a coger o no? —La cajera le pone el cambio sobre el mostrador. Detrás, alguien resopla. Otro se queja en voz alta.

Samantha agarra el sándwich, lo guarda y se aparta de la fila.
Cuando vuelve a buscarlo con la mirada, el chico ya no está.

**Enlaces**
- «Acercarse a la mesa»: solo si no tiene el Dibujo; va a `Cafetería Mesa`.
- «Volver al hall»: va a `Hall`; marca la vuelta de sala (D-36).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El cristal de la barra está tibio por el calor de las lámparas» (temperatura; las lámparas salen del texto base).
- «que suelta un pitido seco» (sonido de la caja).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
