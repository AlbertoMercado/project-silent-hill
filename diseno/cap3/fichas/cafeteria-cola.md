---
id: cap3/cafeteria/cola
capitulo: 3
estado: esqueleto
pasaje:
aprobacion:
tipo: escena
personajes: [samantha, justin]
lugares: [hospital]
lee_estado: [$estado's cap3's cola]
escribe_estado: [$estado's cap3's cola, $estado's inventario (Sándwich) (guarda)]
salidas: [cap3/cafeteria]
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
<!-- Texto del autor. La IA no lo inventa. Lo rellena preparacion-pasaje. -->

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->

