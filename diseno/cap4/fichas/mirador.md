---
id: cap4/mirador
capitulo: 4
estado: implementada
pasaje: Mirador
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (mirador, cheshire, papeles, lugares, fase)]
escribe_estado: [c4's mirador (guarda)]
salidas: [Campo Abierto, Fachada, Papeles, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Mirador». Decisiones: D4-03, D4-21 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Desde un sitio algo elevado, Samantha ve que no hay adónde ir: la isla, el agua, la niebla y, arriba, la mansión.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Primera visita** (guarda: `mirador` visitado): se ven el hospital, el agua alrededor y la niebla que oculta la otra orilla: no hay adónde ir (esquema, mensaje 2). En lo alto, la mansión con luces encendidas, que le resulta extraña. Ver la mansión no pone en marcha la cuenta atrás (D4-21).
- **Primera visita:** un ruido; ladera abajo, alguien se incorpora y huye, se le caen unos papeles y se pierde en la niebla: es la pista de los papeles (autor, 2026-12-20; sustituye a «algo blanco entre los arbustos»). Es un enfermero cualquiera del hospital que transportaba documentos, pero el texto no lo identifica (T-184).
- **Visitas repetidas,** mientras los papeles queden sin leer: se ven tirados ladera abajo, sin recoger.
- **Con Cheshire:** empuja hacia la mansión; si Samantha mira hacia los papeles, dice que es una pérdida de tiempo, pero no se lo impide.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Explicar la isla o la mansión.

## Tono
Desolación, y una curiosidad inquieta por la mansión.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Primera visita (guarda `mirador`): la vista completa, «¿Es una isla?» (con Cheshire, se encoge de hombros; sola, murmura) y la huida con los papeles. Visitas repetidas: una línea de ubicación y, si quedan sin leer, los papeles; con Cheshire, la pullita general (D4-15), sin pulla propia (autor). En la cuenta, lo que muestre `_frag/cap4/llegada`. **En la persecución, solo una línea de ubicación**, `_frag/cap4/llegada` y los caminos (autor, 2026-12-20; D4-27).

## Narración
<!-- Borrador de la IA sobre las indicaciones del autor (2026-12-20; regla «Huecos», T-182), aceptado por él: del autor son la vista panorámica en la que todo acaba en el agua, «¿Es una isla?», el encogerse de hombros de Cheshire, el murmullo sola, el ruido y la huida con los papeles, los papeles sin recoger en las visitas siguientes y la ubicación breve. La IA redactó el texto, con la mansión extraña (EXT-05) y la frase de Cheshire sobre los papeles (hecho obligatorio). La figura es un enfermero cualquiera (autor), pero Samantha no llega a verlo: no se identifica (T-184).
Va después de `_frag/cap4/llegada`; los caminos y la charla, al final, no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Primera visita (guarda: `mirador` visitado)**
El sendero sube hasta un pequeño saliente, algo más alto que el resto del terreno. Samantha llega sin aliento y, por primera vez desde que salió, puede verlo todo.
Abajo queda el hospital, gris y enorme, con sus hileras de ventanas. A su alrededor se extienden la hierba, los arbustos y el campo abierto por el que ha pasado. Más allá, la tierra se acaba. Samantha gira despacio sobre sí misma: mire hacia donde mire, el terreno termina en agua, una superficie oscura y quieta que se pierde en la niebla. No se ve ninguna otra orilla.
En lo alto, por encima de ella, se recorta una mansión con las ventanas encendidas. Hay algo en ella que le resulta extraño, aunque no sabría decir qué.
**Con Cheshire:**

(text-colour:yellow)[Samantha:] —¿Es una isla?

Samantha mira a Cheshire, buscando en su cara alguna respuesta. Cheshire solo se encoge de hombros, sin decir nada.
**Sola:**

(text-colour:yellow)[Samantha:] —¿Es una isla? —murmura—. ¿Cómo se supone que voy a salir de aquí…?

**Sigue (primera visita):**
Un crujido de ramas la hace girarse. Ladera abajo, entre los arbustos, una figura se incorpora de golpe y echa a correr. Al hacerlo se le caen unos papeles, que quedan desperdigados entre la maleza. Antes de que Samantha pueda distinguir quién es, la figura se pierde en la niebla.
**Con Cheshire:**

(text-colour:purple)[Cheshire: ] —Ni lo pienses —dice, señalando la mansión con la barbilla—. Eso es perder el tiempo.

**Visitas repetidas**
Desde el mirador se ven el hospital, el agua y la niebla. En lo alto, las luces de la mansión siguen encendidas.
**Si los papeles siguen sin leer:**
Ladera abajo, entre los arbustos, siguen los papeles desperdigados que nadie ha recogido.
**Persecución (solo esto)**
El mirador. Abajo, el agua; arriba, las luces de la mansión.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar**
`_frag/cap4/llegada`.
**Primera visita (guarda: `mirador` visitado)**
El sendero sube hasta un pequeño saliente, algo más alto que el resto del terreno. Samantha llega sin aliento, con el corazón golpeándole en el pecho, y, por primera vez desde que salió, puede verlo todo. Aquí arriba el viento sopla más fuerte y le enfría el sudor de la frente.
Abajo queda el hospital, gris y enorme, con sus hileras de ventanas. A su alrededor se extienden la hierba, los arbustos y el campo abierto por el que ha pasado. Más allá, la tierra se acaba. Samantha gira despacio sobre sí misma: mire hacia donde mire, el terreno termina en agua, una superficie oscura y quieta que se pierde en la niebla. No se ve ninguna otra orilla. Solo se oye, muy abajo, el agua lamiendo las rocas.
En lo alto, por encima de ella, se recorta una mansión con las ventanas encendidas. Hay algo en ella que le resulta extraño, aunque no sabría decir qué.
**Con Cheshire:**

(text-colour:yellow)[Samantha:] —¿Es una isla?

Samantha mira a Cheshire, buscando en su cara alguna respuesta. Cheshire solo se encoge de hombros, sin decir nada.
**Sola:**

(text-colour:yellow)[Samantha:] —¿Es una isla? —murmura—. ¿Cómo se supone que voy a salir de aquí…?

**Sigue (primera visita):**
Un crujido de ramas la hace girarse. Ladera abajo, entre los arbustos, una figura se incorpora de golpe y echa a correr. Al hacerlo se le caen unos papeles, que quedan desperdigados entre la maleza. Antes de que Samantha pueda distinguir quién es, la figura se pierde en la niebla.
**Con Cheshire:**

(text-colour:purple)[Cheshire: ] —Ni lo pienses —dice, señalando la mansión con la barbilla—. Eso es perder el tiempo.

**Visitas repetidas**
Desde el mirador se ven el hospital, el agua y la niebla. En lo alto, las luces de la mansión siguen encendidas.
**Si los papeles siguen sin leer:**
Ladera abajo, entre los arbustos, siguen los papeles desperdigados que nadie ha recogido.
**Persecución (solo esto)**
El mirador. Abajo, el agua; arriba, las luces de la mansión.
**Al final**
`_frag/cap4/caminos` y `_frag/cap4/charla`.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «con el corazón golpeándole en el pecho» (tacto; viene de subir sin aliento).
- «Aquí arriba el viento sopla más fuerte y le enfría el sudor de la frente» (tacto, temperatura; el frío, detalle permitido).
- «Solo se oye, muy abajo, el agua lamiendo las rocas» (sonido; el agua alrededor, EXT-01).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
