---
id: cap3/habitacion-207
capitulo: 3
estado: implementada
pasaje: Habitación 207
aprobacion: 2026-12-13
tipo: hub
personajes: [samantha, cheshire]
lugares: [hab207]
lee_estado: [$estado's heredado's cap2's cuchillo, $estado's cap3's cuchillo]
escribe_estado: [cordura +1 (en el enlace del baño)]
salidas: [cap3/207/cama, cap3/207/escritorio, cap3/207/bano, _frag/cordura/cambiar]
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
- Mini-hub: puede mirar la cama, el escritorio o el baño (D-24). Ir al baño suma cordura +1 en cada visita (S-2), dentro del enlace.
- Se ve una sola vez: a la 207 se llega una única vez (`Marta Atrapada` o `Marta Desarme`, solo en el segundo encuentro). Decidido por el autor (2026-12-05, T-060; T-088): las subescenas no vuelven aquí; cada una termina con la llamada de Cheshire (como el `.twee`) y ofrece las otras dos acciones, «Acercarse a la puerta» e «Ignorarla». Antes (D-40): las subescenas volvían aquí y este pasaje pintaba la llamada y los enlaces de la puerta, con su afinidad.
- La habitación es la de L207-01: escritorio metálico con silla, pequeña ventana alta con tres barrotes, baño lateral, cama con colchón hundido.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Habitacion 207» del `.twee`.
- L207-01, L207-04.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11)

## Tono
Encierro, cansancio y una llamada inesperada.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Herida del antebrazo (el cuchillo del cap. 2 es `utilizado` o `entregado`, o `$estado's cap3's cuchillo` es usado o perdido; tras `Marta Desarme`, siempre): al dolor de la muñeca se suma el escozor del corte (caso 2). Si no, solo la muñeca (caso 1). Decidido por el autor (2026-12-05).

## Narración
<!-- Texto del autor (T-060): base, «Habitacion 207» del .twee, sin la primera línea (la escena anterior ya acaba con la llave y el «Clac»), en presente, con «le recuerdan» y ajustado a L207-01 (escritorio metálico; ventana pequeña, alta y con barrotes, a la que no se puede asomar). «Marta, la huida, la persecución» en lugar de «la consulta…», porque puede llegar desde la recepción. El dolor, en la muñeca (Marta siempre la agarra de ella) y, con herida, también el corte. Decidido por el autor (2026-12-05).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
Samantha permanece quieta unos segundos, escuchando los pasos de Marta alejarse por el pasillo. Solo entonces se atreve a girarse hacia el interior de la habitación.
Todo está exactamente igual que la primera vez.
El escritorio metálico sigue bajo la pequeña ventana alta, por la que apenas entra la luz. El cajón torcido aún parece pedir ayuda para cerrarse, y sobre el metal, el polvo ha vuelto a dibujar las mismas líneas que sus dedos borraron horas atrás.
El somier oxidado sigue chirriando al menor movimiento del aire, como si respirara con ella. La puerta del baño, entreabierta, deja ver el reflejo velado del espejo interior, un rectángulo gris donde el rostro de Samantha parece negarse a existir.
El tiempo no ha pasado, o tal vez lo ha hecho solo para ella.

**Caso 1. Sin herida en el antebrazo**

Una parte de su mente quiere creer que todo lo anterior —Marta, la huida, la persecución— ha sido un sueño. Pero el dolor en la muñeca, la garganta seca y el temblor en las manos le recuerdan que es real.

**Caso 2. Con la herida del antebrazo**

Una parte de su mente quiere creer que todo lo anterior —Marta, la huida, la persecución— ha sido un sueño. Pero el dolor en la muñeca, el escozor del corte en el antebrazo, la garganta seca y el temblor en las manos le recuerdan que es real.

**Texto común (los dos casos)**

O tan real como puede ser en aquel lugar.
Samantha alza la vista hacia la ventana. Está demasiado alta para asomarse; entre los tres barrotes, el cristal, cubierto de una fina película blanquecina, apenas deja pasar una luz sucia. Siente cómo el aire estancado le oprime el pecho.
Todo huele igual que antes: a desinfectante barato, a ropa húmeda, a resignación.
Volver a esta habitación es como volver a un pensamiento del que había intentado escapar.
El silencio es tan espeso que parece observarla.
Durante un instante cree oír algo —un leve maullido, un eco familiar—, pero se desvanece antes de que pueda distinguirlo.
Samantha respira hondo.

**Enlaces**
- «Tumbarse en la cama»: va a `207 Cama`.
- «Inspeccionar el escritorio»: va a `207 Escritorio`.
- «Ir al baño»: cordura +1 (`_frag/cordura/cambiar`) y va a `207 Baño`.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Samantha permanece quieta unos segundos, escuchando los pasos de Marta alejarse por el pasillo, cada vez más débiles, hasta que el eco se apaga. Solo entonces se atreve a girarse hacia el interior de la habitación.
Todo está exactamente igual que la primera vez.
El escritorio metálico sigue bajo la pequeña ventana alta, por la que apenas entra la luz. El cajón torcido aún parece pedir ayuda para cerrarse, y sobre el metal, el polvo ha vuelto a dibujar las mismas líneas que sus dedos borraron horas atrás.
El somier oxidado sigue chirriando al menor movimiento del aire, como si respirara con ella. La puerta del baño, entreabierta, deja ver el reflejo velado del espejo interior, un rectángulo gris donde el rostro de Samantha parece negarse a existir.
El tiempo no ha pasado, o tal vez lo ha hecho solo para ella.

**Caso 1. Sin herida en el antebrazo**

Una parte de su mente quiere creer que todo lo anterior —Marta, la huida, la persecución— ha sido un sueño. Pero el dolor en la muñeca, la garganta seca y el temblor en las manos le recuerdan que es real.

**Caso 2. Con la herida del antebrazo**

Una parte de su mente quiere creer que todo lo anterior —Marta, la huida, la persecución— ha sido un sueño. Pero el dolor en la muñeca, el escozor del corte en el antebrazo, la garganta seca y el temblor en las manos le recuerdan que es real.

**Texto común (los dos casos)**

O tan real como puede ser en aquel lugar.
Samantha alza la vista hacia la ventana. Está demasiado alta para asomarse; entre los tres barrotes, el cristal, cubierto de una fina película blanquecina, apenas deja pasar una luz sucia. Siente cómo el aire estancado, frío y con olor a metal oxidado, le oprime el pecho.
Todo huele igual que antes: a desinfectante barato, a ropa húmeda, a resignación.
Volver a esta habitación es como volver a un pensamiento del que había intentado escapar.
El silencio es tan espeso que parece observarla.
Durante un instante cree oír algo —un leve maullido, un eco familiar—, pero se desvanece antes de que pueda distinguirlo.
Samantha respira hondo.

**Enlaces**
- «Tumbarse en la cama»: va a `207 Cama`.
- «Inspeccionar el escritorio»: va a `207 Escritorio`.
- «Ir al baño»: cordura +1 (`_frag/cordura/cambiar`) y va a `207 Baño`.

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «cada vez más débiles, hasta que el eco se apaga» (sonido; los pasos de Marta que ya estaban).
- «frío y con olor a metal oxidado», en el aire estancado (temperatura y olor; L207-04).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
