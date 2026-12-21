---
id: cap4/campo-abierto
capitulo: 4
estado: implementada
pasaje: Campo Abierto
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [c4 (cheshire, discusion, dibujo, lugares, fase), inventario]
escribe_estado: [c4's cheshire = buscando (guarda)]
salidas: [Fuera de Blackwood, Valla Rota, Mirador, Lago, Campo Cheshire, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Campo Abierto». Decisiones: D4-12, D4-13 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Un campo abierto en el centro de la isla, donde Cheshire busca algo con ansiedad.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Empieza con `_frag/cap4/llegada` (lo que dejó el movimiento).
- **Cheshire buscando** (si no acompaña ni se fue): se toca los bolsillos, rebusca, ansiosa: «¿Dónde está?… No puedo haberlo perdido…», «No… No, por favor, no…» (texto del autor, 2026-12-18; antes, la frase del borrador, «Sin el dibujo»). Guarda de primera vez: `cheshire` buscando.
- Opción «Acercarse a Cheshire» → `Campo Cheshire` si lleva el dibujo o aún no ha discutido (D4-12).
- Desde aquí se ve hacia dónde sube el terreno (el mirador) y el sendero del lago.
- Las pistas del camino (D4-09): dónde quedan las luces de la mansión; los enlaces que acercan «suben».
- Termina con los caminos de la ubicación (su tabla de `_datos/cap4/caminos/` y `_frag/cap4/caminos`), y con la charla (`_frag/cap4/charla`) si toca.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Explicar qué es el exterior, por qué el hospital está en una isla o qué son Cheshire y la mujer (M-07, MUJ-04, CHE-10).
- Números de cordura o de afinidad en el texto (D-27).
- Que Cheshire diga qué busca (H-16 se siembra sin explicar).

## Tono
Inquietud; Cheshire fuera de su papel habitual.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
La descripción, siempre. Cheshire buscando: la escena la primera vez (guarda); en las visitas siguientes, una frase antes de la discusión y otra, del autor, después (`discusion`; la opción de acercarse ya no sale, D4-12). Cheshire acompañando o ida: las huellas de su búsqueda (ida también si Samantha no entró en la mansión mientras Cheshire buscaba; autor, 2026-12-21, D4-21). En la cuenta, lo que muestre `_frag/cap4/llegada`. **En la persecución, solo una línea de ubicación** (caso «Persecución» de «Narración»), `_frag/cap4/llegada` y los caminos (autor, 2026-12-18 y 2026-12-20; D4-27).

## Narración
<!-- Texto del autor (2026-12-18), pulido con él en preparacion-pasaje: la escena de Cheshire buscando (ortografía, formato de diálogo, «shorts» por CHE-02). **La descripción del campo, la frase de las visitas antes de la discusión y la de las huellas las propuso la IA a petición del autor** («puedes proponerla […] y luego en la tarea de enriquecer saldrá mejor»); las huellas son idea suya. generacion-pasaje puede trabajarlas más que el resto, sin cambiar lo que muestran: el terreno que sube (mirador), el sendero que baja hacia el agua (lago), el hospital lejos y las luces en lo alto (D4-09). No se nombra la isla: Samantha lo descubre en el mirador (EXT-05).
Va después de `_frag/cap4/llegada`; «Acercarse a Cheshire», los caminos y la charla, al final, no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Siempre: la descripción**
El campo se abre ante Samantha, llano y despejado. La hierba, alta y húmeda, le moja los tobillos a cada paso, y la niebla flota a ras de suelo. A lo lejos queda la silueta del hospital. Hacia un lado, el terreno empieza a subir, cada vez más empinado; hacia el otro, un sendero estrecho baja entre la hierba y se pierde en la niebla, donde parece haber agua. En lo alto, las luces siguen brillando entre la niebla.
**Cheshire buscando, la primera vez (guarda: pasa a `buscando`)**
Samantha se acerca y encuentra a Cheshire en mitad del campo, pero parece diferente. En lugar de su energía jovial y sarcástica, ahora parece ansiosa. Va de un lado a otro sin parar de tocarse los bolsillos de los shorts, e incluso se palpa el resto del cuerpo.

(text-colour:purple)[Cheshire: ] —¿Dónde está? —repite una y otra vez, con la vista en el suelo—. No puedo haberlo perdido…

Se acerca a unas piedras y las aparta para mirar debajo. Llega incluso a rascar la tierra.

(text-colour:purple)[Cheshire: ] —No… No, por favor, no…

**Cheshire buscando, visitas siguientes antes de la discusión**
Cheshire sigue allí, rebuscando entre la hierba, sin levantar la vista.
**Cheshire buscando, visitas después de la discusión (texto del autor)**
Cheshire sigue en su búsqueda. Su cara muestra cada vez más desesperación, y sus gestos son cada vez más ansiosos. Samantha no quiere discutir, y sabe que ahora mismo llamar su atención solo conseguiría enfadarla más.
**Cheshire acompaña o se fue**
En el centro del campo, la tierra removida y las piedras apartadas recuerdan la búsqueda de Cheshire.
**Persecución (solo esto; propuesta de la IA aceptada por el autor, 2026-12-20)**
El campo abierto, con la niebla a ras de suelo.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Al empezar**
`_frag/cap4/llegada`.
**Siempre (salvo en la persecución): la descripción**
El campo se abre ante Samantha, llano y despejado. La hierba, alta y húmeda, le moja los tobillos a cada paso, y la niebla flota a ras de suelo. No se oye nada más que el roce de la hierba contra sus piernas. A lo lejos queda la silueta del hospital.
Hacia un lado, el terreno empieza a subir, cada vez más empinado; hacia el otro, un sendero estrecho baja entre la hierba y se pierde en la niebla, donde parece haber agua. En lo alto, las luces siguen brillando entre la niebla.
**Cheshire buscando, la primera vez (guarda: pasa a `buscando`)**
Samantha se acerca y encuentra a Cheshire en mitad del campo, pero parece diferente. En lugar de su energía jovial y sarcástica, ahora parece ansiosa. Va de un lado a otro, aplastando la hierba con las botas, sin parar de tocarse los bolsillos de los shorts, e incluso se palpa el resto del cuerpo.

(text-colour:purple)[Cheshire: ] —¿Dónde está? —repite una y otra vez, con la vista en el suelo—. No puedo haberlo perdido…

Se acerca a unas piedras y las aparta para mirar debajo. Llega incluso a rascar la tierra con sus uñas negras.

(text-colour:purple)[Cheshire: ] —No… No, por favor, no…

**Cheshire buscando, visitas siguientes antes de la discusión**
Cheshire sigue allí, rebuscando entre la hierba, sin levantar la vista.
**Cheshire buscando, visitas después de la discusión**
Cheshire sigue en su búsqueda. Su cara muestra cada vez más desesperación, y sus gestos son cada vez más ansiosos. Samantha no quiere discutir, y sabe que ahora mismo llamar su atención solo conseguiría enfadarla más.
**Cheshire acompaña o se fue**
En el centro del campo, la tierra removida y las piedras apartadas recuerdan la búsqueda de Cheshire.
**Persecución (solo esto)**
El campo abierto, con la niebla a ras de suelo.
**Enlaces**
- «Acercarse a Cheshire»: si busca y (lleva el dibujo o no han discutido); lleva a `Campo Cheshire`.
**Al final**
`_frag/cap4/caminos` y `_frag/cap4/charla`.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «No se oye nada más que el roce de la hierba contra sus piernas» (sonido, tacto).
- «aplastando la hierba con las botas», Cheshire buscando (botas altas de cuero, CHE-02).
- «con sus uñas negras», al rascar la tierra (uñas negras, CHE-01).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
