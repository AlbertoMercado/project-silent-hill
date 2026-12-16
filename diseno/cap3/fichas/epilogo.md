---
id: cap3/epilogo
capitulo: 3
estado: implementada
pasaje: Epílogo
aprobacion: 2026-12-13
tipo: escena
personajes: [mujer]
lugares: []
lee_estado: [$estado's verdad, $estado's inventario (Dibujo), $estado's heredado's cap2 (encuentro, herida, cuchillo, cheshire), $estado's cap3 (cuchillo, salida, acertijo, deportista, cafeteria, cola, expedientes, cheshire_hall, habitacion_207, escalera)]
escribe_estado: [$codigo_final (con _frag/codigo/generar)]
salidas: [_frag/codigo/generar]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Epílogo». Decisiones: D-25; C-17 (M-04, MUJ-07; T-058, T-061) (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Escena final, fuera de la mirada de Samantha: la mujer de la planta 3 araña una pared, y los arañazos dan el código para el capítulo 4.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Una habitación oscura; se oyen ruidos de algo que rasca la pared (esquema).
- La oscuridad se aclara: la extraña mujer de la planta 3, encorvada, araña incansable la pared (esquema, MUJ-01).
- Se detiene, gira la cabeza para mirar por encima del hombro y sale corriendo a cuatro patas hacia la oscuridad (esquema, MUJ-02). Al girar la cabeza mira a cámara, es decir, al lector (decidido por el autor, 2026-12-02, T-061).
- Deja a la vista la pared: los arañazos parecen formar una palabra (esquema). Son el código de salida entero, con los «_»; como es una tira sin espacios, parece una sola palabra (MUJ-07).
- El código sale una sola vez, completo, al final del epílogo y dentro de la ficción (M-04): ninguna pieza se repite, ni se parte, ni aparece fuera de los arañazos (ni rótulo aparte ni Cheshire).
- El código de salida lo genera `_frag/codigo/generar` (D-25) y se enseña con `(verbatim-print:)`. Desde P-003 es `PALABRA_REGISTRO_C_A`: la PALABRA del cap. 3 y el registro de 15 posiciones con su carácter de control (D-25, T-157, T-163). El texto de la escena no cambia.
- Se muestra en texto legible y en el mismo contenedor que el papel del cap. 2 (`<div class="pagina-libro normas-juego"><h3>…</h3></div>` de `Capitulo 2/fuente/final.twee`): mayúsculas, sin espacios, con los «_», tal como lo genera el juego (M-04; decidido por el autor, 2026-12-02, T-061). *Porqué:* sigue el precedente del cap. 2 y no hace falta un estilo nuevo que tenga que distinguir «_» de «-» (RED-HANDED, MY-WAY).
- Termina con «FIN CAPÍTULO 3», como los caps. 1 y 2.
- Etiqueta `no-hud`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
-

## Prohibido
- Explicar qué es la mujer (MUJ-04, MUJ-05).
- Explicar las piezas del código o qué significa cada una (M-04): la narración describe el soporte (los arañazos), no lo que dicen.

## Tono
Horror quieto; cierre de capítulo como en los anteriores.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna.

## Narración
<!-- Borrador desde el esquema (T-060): el .twee no tiene epílogo. MUJ-01, MUJ-02, MUJ-07, M-04, T-061; precedente, el final del cap. 2 (`Capitulo 2/fuente/final.twee`: «a ti», contenedor del papel). DUDA (mirar a cámara): opción a, «Te miran a ti». Lo que lee la ficha (verdad, cuchillo, Dibujo; desde T-157, también el resto del registro) solo sirve para generar el código: el texto no cambia. Sin enlaces; etiqueta `no-hud`. Aprobado por el autor (2026-12-09).
Texto plano: la implementación lo traduce a Harlowe. -->
Oscuridad.
Durante unos segundos no hay nada más. Solo un sonido.
Un rascar lento, insistente. Algo duro arrastrándose contra una superficie lisa, una y otra vez, con la paciencia de quien no tiene otra cosa que hacer.
Poco a poco, la oscuridad se aclara lo justo para distinguir una habitación desnuda.
Y, en un rincón, una figura encorvada contra la pared.
Es una mujer. Una bata blanca, grande y manchada, le cuelga de los hombros huesudos. El pelo, rubio y apagado, le cae en mechones enredados sobre la espalda. Tiene los brazos alzados y las uñas largas clavadas en la pintura, y las arrastra hacia abajo, una y otra vez, sin descanso. Cada trazo deja un surco blanquecino en la pared y un chirrido que eriza la piel.
Rasca. Rasca. Rasca.
De pronto, se detiene.
El silencio cae de golpe, más pesado que el ruido.
La mujer gira la cabeza despacio, por encima del hombro, en un ángulo que un cuello no debería permitir. Entre los mechones asoman dos ojos azules, desorbitados, que no miran a la habitación.
Te miran a ti.
Un segundo. Dos.
Entonces se deja caer a cuatro patas y sale corriendo, con los codos y las rodillas doblados como una araña, hasta que la oscuridad se la traga.
La pared queda a la vista.
Los arañazos se cruzan y se superponen, profundos, torcidos, como trazados por una mano que no sabe escribir. Y, sin embargo, parecen formar una palabra:

**[Código de salida]** El que genera `_frag/codigo/generar` (D-25), una sola vez, con `(verbatim-print:)`, en el contenedor del papel del cap. 2 (`<div class="pagina-libro normas-juego"><h3>…</h3></div>`): mayúsculas, sin espacios, con los «_».
FIN CAPÍTULO 3 (con el formato de título de los caps. 1 y 2)

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
Oscuridad.
Durante unos segundos no hay nada más. Solo un sonido.
Un rascar lento, insistente. Algo duro arrastrándose contra una superficie lisa, una y otra vez, con la paciencia de quien no tiene otra cosa que hacer.
Poco a poco, la oscuridad se aclara lo justo para distinguir una habitación desnuda. El aire huele a polvo y a humedad.
Y, en un rincón, una figura encorvada contra la pared.
Es una mujer. Una bata blanca, grande y manchada, le cuelga de los hombros huesudos. El pelo, rubio y apagado, le cae en mechones enredados sobre la espalda. Tiene los brazos alzados y las uñas largas clavadas en la pintura, y las arrastra hacia abajo, una y otra vez, sin descanso. Cada trazo deja un surco blanquecino en la pared y un chirrido que eriza la piel.
Rasca. Rasca. Rasca.
De pronto, se detiene.
El silencio cae de golpe, más pesado que el ruido.
La mujer gira la cabeza despacio, por encima del hombro, en un ángulo que un cuello no debería permitir. Entre los mechones asoman dos ojos azules, desorbitados, que no miran a la habitación.
Te miran a ti.
Un segundo. Dos.
Entonces se deja caer a cuatro patas y sale corriendo, con los codos y las rodillas doblados como una araña. El roce de las uñas contra el suelo se aleja hasta que la oscuridad se la traga.
La pared queda a la vista.
Los arañazos se cruzan y se superponen, profundos, torcidos, como trazados por una mano que no sabe escribir. Y, sin embargo, parecen formar una palabra:

**[Código de salida]** El que genera `_frag/codigo/generar` (D-25), una sola vez, con `(verbatim-print:)`, en el contenedor del papel del cap. 2 (`<div class="pagina-libro normas-juego"><h3>…</h3></div>`): mayúsculas, sin espacios, con los «_».
FIN CAPÍTULO 3 (con el formato de título de los caps. 1 y 2)

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El aire huele a polvo y a humedad» (olor; olores recurrentes de `bible/estilo.md`).
- «El roce de las uñas contra el suelo se aleja» (sonido; las uñas largas ya estaban, MUJ-01). Parte en dos la frase de la huida, sin cambiar el orden: se deja caer, corre, la oscuridad se la traga.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
