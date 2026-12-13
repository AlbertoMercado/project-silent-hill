---
id: cap3/biblioteca
capitulo: 3
estado: implementada
pasaje: Biblioteca
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's cap3 (biblioteca, acertijo)]
escribe_estado: [$estado's cap3's biblioteca (guarda); $estado's cap3's consulta (enlace)]
salidas: [cap3/biblioteca/pasillos, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Biblioteca». Decisiones: D-21; HOS-06, SAM-12 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha entra en una biblioteca en silencio, tropieza con un carrito y la recepcionista la reprende.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Varios pasillos con mesas alargadas entre estanterías llenas de libros y un pequeño escritorio con una mujer que hace de recepción (esquema, HOS-06).
- Silencio completo. Samantha avanza mirando las estanterías, algo fascinada: siempre le gustó leer, le resulta reconfortante (esquema, SAM-12).
- Tropieza con un carrito de dejar libros; el ruido es ensordecedor y todos se giran hacia ella (esquema).
- La recepcionista se levanta y le dice que no se puede hacer ruido y que, si no sabe estar en silencio, se marche; Samantha se disculpa (esquema).
- Opciones: explorar los pasillos (mientras no tenga el acertijo, D-21) y volver al hall, que marca la vuelta de sala (D-36).
- La primera visita se marca con guarda (D-34).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Recepcionista y lectores: figurantes (M-14).

## Prohibido
- Explicar las incoherencias del lugar o de las heridas (M-07)

## Tono
Calma rota por el estruendo; vergüenza.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- Segunda visita y siguientes: solo Samantha entrando y la recepcionista mirándola de malas maneras (esquema, D-21).

## Narración
<!-- Texto del autor (T-060): sin base en el .twee (pasaje vacío); borrador desde el esquema (línea 63), SAM-12 y D-21, aprobado tal cual por el autor (2026-12-03).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Primera visita**

La puerta se cierra a su espalda sin hacer ruido, y Samantha se queda quieta un momento en la entrada.
El silencio aquí es distinto. No es el silencio hueco de los pasillos del hospital, sino uno espeso y cuidado, como si alguien lo hubiera ido colocando con esmero, libro a libro. La sala se abre en varios pasillos largos, con mesas alargadas entre estanterías que suben casi hasta el techo, repletas de lomos de todos los colores y grosores. Junto a la entrada, tras un pequeño escritorio que hace de recepción, una mujer pasa las hojas de un registro sin levantar la vista.
En las mesas hay gente leyendo. Inclinados sobre los libros, inmóviles, como si llevaran ahí desde siempre. Nadie habla. Nadie la mira.
Samantha avanza despacio entre las estanterías, con la cabeza ladeada para leer los títulos. Algo se le afloja en el pecho sin que se dé cuenta. Siempre le gustó leer. Hay algo reconfortante en el olor a papel viejo, en las filas ordenadas de libros, en la promesa de todas esas historias esperando a que alguien las abra. Por un instante, el hospital, Marta y el doctor quedan muy lejos.
Tan absorta va que no ve el carrito.
Se lo lleva por delante con la cadera. El carrito se tambalea, choca contra la estantería y los libros que lleva encima se desploman contra el suelo, uno tras otro, en una cascada de golpes secos. En aquel silencio, el estruendo es ensordecedor.
Todas las cabezas se giran hacia ella a la vez.
La recepcionista se levanta del escritorio. Sus pasos, cortos y rápidos, son lo único que se oye mientras se acerca. Se planta frente a Samantha con los labios apretados.
(text-colour:grey)[Recepcionista:] —Aquí no se puede hacer ruido —susurra, y el susurro corta más que un grito—. Si no sabes estar en silencio, márchate.
(text-colour:yellow)[Samantha:] —Lo… lo siento —murmura Samantha, con la cara ardiendo—. No lo he visto.
La mujer la sostiene con la mirada un segundo más. Luego vuelve a su escritorio. Una a una, las cabezas regresan a sus libros, y el silencio se cierra otra vez sobre la sala, como el agua sobre una piedra.

**Segunda visita y siguientes**

Samantha vuelve a entrar en la biblioteca, esta vez con mucho cuidado de dónde pone los pies. Todo sigue igual: el silencio espeso, los pasillos de estanterías, los lectores inmóviles sobre sus libros.
Desde su escritorio, la recepcionista levanta la vista y la sigue con la mirada, con los labios apretados, como si esperara el próximo estruendo. Samantha agacha la cabeza y procura no hacer ni un ruido.

**Enlaces**
- «Explorar los pasillos»: solo si no tiene el acertijo.
- «Volver al hall»: siempre; marca la vuelta de sala (D-36).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Primera visita**

La puerta se cierra a su espalda sin hacer ruido, y Samantha se queda quieta un momento en la entrada. El aire es más templado que en el hall.
El silencio aquí es distinto. No es el silencio hueco de los pasillos del hospital, sino uno espeso y cuidado, como si alguien lo hubiera ido colocando con esmero, libro a libro. La sala se abre en varios pasillos largos, con mesas alargadas entre estanterías que suben casi hasta el techo, repletas de lomos de todos los colores y grosores. Junto a la entrada, tras un pequeño escritorio que hace de recepción, una mujer pasa las hojas de un registro sin levantar la vista.
En las mesas hay gente leyendo. Inclinados sobre los libros, inmóviles, como si llevaran ahí desde siempre. Nadie habla. Nadie la mira.
Samantha avanza despacio entre las estanterías, con la cabeza ladeada para leer los títulos. Algo se le afloja en el pecho sin que se dé cuenta. Siempre le gustó leer. Hay algo reconfortante en el olor a papel viejo, en las filas ordenadas de libros, en la promesa de todas esas historias esperando a que alguien las abra. Por un instante, el hospital, Marta y el doctor quedan muy lejos.
Tan absorta va que no ve el carrito.
Se lo lleva por delante con la cadera. El borde se le clava en el costado. El carrito se tambalea, choca contra la estantería y los libros que lleva encima se desploman contra el suelo, uno tras otro, en una cascada de golpes secos. Del suelo sube un olor a polvo y a papel. En aquel silencio, el estruendo es ensordecedor.
Todas las cabezas se giran hacia ella a la vez.
La recepcionista se levanta del escritorio. Sus pasos, cortos y rápidos, son lo único que se oye mientras se acerca. Se planta frente a Samantha con los labios apretados.
(text-colour:grey)[Recepcionista:] —Aquí no se puede hacer ruido —susurra, y el susurro corta más que un grito—. Si no sabes estar en silencio, márchate.
(text-colour:yellow)[Samantha:] —Lo… lo siento —murmura Samantha, con la cara ardiendo—. No lo he visto.
La mujer la sostiene con la mirada un segundo más. Luego vuelve a su escritorio. Una a una, las cabezas regresan a sus libros, y el silencio se cierra otra vez sobre la sala, como el agua sobre una piedra.

**Segunda visita y siguientes**

Samantha vuelve a entrar en la biblioteca, esta vez con mucho cuidado de dónde pone los pies. Todo sigue igual: el silencio espeso, los pasillos de estanterías, los lectores inmóviles sobre sus libros. Huele a papel viejo.
Desde su escritorio, la recepcionista levanta la vista y la sigue con la mirada, con los labios apretados, como si esperara el próximo estruendo. Samantha agacha la cabeza y procura no hacer ni un ruido.

**Enlaces**
- «Explorar los pasillos»: solo si no tiene el acertijo.
- «Volver al hall»: siempre; marca la vuelta de sala (D-36).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Primera visita: «El aire es más templado que en el hall» (temperatura).
- Primera visita: «El borde se le clava en el costado» (tacto, al chocar con el carrito; sin decir de qué es).
- Primera visita: «Del suelo sube un olor a polvo y a papel» (olor, al caer los libros).
- Vueltas: «Huele a papel viejo» (olor; el mismo «papel viejo» de la primera visita).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
