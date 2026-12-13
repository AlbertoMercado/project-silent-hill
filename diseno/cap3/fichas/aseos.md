---
id: cap3/aseos
capitulo: 3
estado: implementada
pasaje: Aseos
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2 (herida, cuchillo), $estado's inventario, $estado's cap3's aseos, $estado's cap3's cuchillo]
escribe_estado: [$estado's cap3's aseos, cordura +1 (guarda); $estado's cap3's consulta (enlace)]
salidas: [_frag/cordura/cambiar, cap3/hall]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Aseos». Decisiones: D-30, D-33, D-36; HOS-07, M-15 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha entra en los aseos para tomar aire, se echa agua en la cara y se recupera un poco.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha toma aire y se echa agua en la cara (esquema).
- La cordura sube +1, sin pasar de 4, con guarda de primera vez (esquema, D-36).
- El espejo es normal: sin grietas, vaho raro ni deformaciones; solo muestra lo que dice esta ficha y su cara cansada (D-30, HOS-07).
- Solo se visita una vez (esquema).
- El enlace «Volver al hall» marca la vuelta de sala (D-36).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Aseos» y sus cuatro variantes del `.twee`, sin el espejo rajado.

## Prohibido
- El espejo «rajado en una esquina» del `.twee` (D-30).
- Que la herida del antebrazo apunte al corte de la infancia (V-5).
- Explicar las incoherencias del lugar o de las heridas (M-07)

## Tono
Respiro, con inquietud por lo que ve en su cuerpo.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `herida` del cap. 2 es si (BLOOD, REJECT): en el espejo ve un pequeño arañazo en la cara, se pregunta qué demonios le pasaba a aquella mujer y se limpia la herida (esquema).
- Cuchillo del cap. 2 `utilizado` o `entregado` (KNIFE, HOPE): mientras se lava las manos ve una herida reciente en el antebrazo (M-15, SAM-13), que la confunde: ¿cómo y cuándo se la hizo? (esquema).
- Además, si lleva el cuchillo y lo usó en el cap. 2 (`utilizado`, KNIFE): ve la mancha de sangre del filo y lo limpia con culpa (esquema).
- `$estado's cap3's cuchillo` es usado o perdido (hirió a Marta antes de ir a los aseos; DUDA resuelta, opción b): ve la herida reflejada del antebrazo (M-15, D-29); sabe cuándo apareció, no cómo. Si además está la del cap. 2, las dos. Si lleva el cuchillo (`usado`), también la sangre del filo.
- Ninguna de las anteriores (también UNKNOWN, D-33): un pasaje de reflexión en el que trata de poner algunas ideas en su sitio (esquema).

## Narración
<!-- Texto del autor (T-060): base, las cuatro variantes «Aseos» del .twee, en presente, sin el espejo rajado ni empañado (D-30); bloque C y cierre, borrador desde el esquema y la DUDA (b). Aprobado por el autor (2026-12-03).
Texto plano por bloques: la implementación decide cuáles se muestran. La cordura +1 de la primera visita no se ve en el texto. -->
**Entrada (todos los casos)**

Samantha empuja la puerta con el símbolo femenino grabado en la chapa metálica. El chirrido de las bisagras resuena demasiado fuerte en el pasillo vacío.
El interior la recibe con un aire frío y húmedo. Huele a lejía y a tuberías oxidadas, y la bombilla que hay sobre el espejo titubea con un zumbido que parece marcar el tiempo en pequeños latidos.
Se acerca al lavabo y abre el grifo. El agua sale primero marrón, después clara. La recoge en las manos y se la echa a la cara. El frío le golpea la piel y arrastra, por un segundo, la niebla que tiene en la cabeza. Cierra los ojos. Inspira. Cuenta hasta tres. Exhala.

**Bloque A. Arañazo (`herida` del cap. 2 es sí)**

Al levantar la vista, el espejo le devuelve su imagen bajo la luz mortecina. Allí está, en su rostro: un pequeño arañazo, recuerdo del encuentro con aquella mujer en la tercera planta.
Samantha levanta la mano y lo roza con la yema de los dedos.
(text-colour:yellow)[Samantha:] —¿Qué demonios le pasaba a esa mujer…? Espero que no se infecte…
Se moja los dedos y se limpia la herida con cuidado. El eco de las gotas repicando en la loza es lo único que suena en toda la estancia.

**Bloque B. Herida del cap. 2 (cuchillo del cap. 2 `utilizado` o `entregado`)**

Cuando se aparta el cabello del rostro con la palma mojada, descubre la marca en el antebrazo derecho. Es una línea fina, rojiza, apenas inflamada en los bordes, como el dibujo de algo que ha ocurrido hace poco. Samantha se queda inmóvil, y el sonido del agua parece quedarse en pausa. Busca en la memoria el instante en que pudo hacérsela. Recorre la última cadena de recuerdos (el ataque, la carrera, la puerta) y solo encuentra vértices borrosos, destellos sin continuidad.
(text-colour:yellow)[Samantha:] —¿Cuándo…? ¿Cuándo me he hecho esto?
Se pasa la mano por la piel, con cuidado, sin presionar. No hay dolor punzante, solo una ligera molestia que le recuerda que algo ha pasado y que, por alguna razón, su cabeza no lo guarda entero.

**Bloque C. Herida por herir a Marta (cuchillo del cap. 3 `usado` o `perdido`)**

*Si no se ha mostrado el bloque B:*
Al girar las manos bajo el chorro, la ve: la herida del antebrazo derecho. La que se le abrió cuando el cuchillo alcanzó a Marta. Fresca, idéntica a la que le hizo a ella.

*Si se ha mostrado el bloque B:*
Y, junto a esa, la otra. La que se le abrió cuando el cuchillo alcanzó a Marta. Fresca, idéntica a la que le hizo a ella.

*En los dos casos:*
De esa sí sabe cuándo apareció. Lo que no sabe es cómo. Nadie la tocó. Fue ella quien dio el golpe.
Pone el antebrazo bajo el grifo y deja que el agua fría se lleve el escozor. La pregunta no se la lleva.

**Bloque D. Sangre en el filo (lleva el cuchillo y tiene sangre: cuchillo del cap. 3 `usado`, o `guardado` con el del cap. 2 `utilizado`)**

Entonces recuerda la hoja metida en la cintura del pantalón: el cuchillo que Cheshire le dio. Lo saca con un gesto mecánico. La sangre reseca del filo se ve más oscura bajo la luz mortecina. Un nudo le baja por la garganta. Lo sostiene un instante, sin mirar, sintiendo la textura fría del metal contra la base de los dedos.
Coge unas servilletas del dispensador y empieza a frotar la hoja con manos temblorosas, como si limpiarla pudiera borrar algo más que la sangre. El ruido del papel raspando el metal le resulta excesivo en la habitación silenciosa. Cada pasada es una pregunta sin respuesta.
Cuando termina, guarda el cuchillo en la cintura del pantalón con movimientos rápidos que pretenden ser tranquilos, y lo cubre con la camiseta, como si al ocultarlo pudiera ocultar también la sensación de vértigo que la invade. Deja las servilletas arrugadas en el borde del lavabo.

**Bloque E. Reflexión (ninguno de los bloques A a D; también UNKNOWN)**

Samantha se apoya en el lavabo con ambas manos. El mármol frío bajo la piel la ancla en el presente. Respira hondo y deja que la tensión de los últimos minutos se le escape poco a poco de los hombros.
La conversación con el doctor Hartmann sigue dando vueltas en su cabeza, como un eco insistente. Sus palabras parecen tener sentido, pero hay algo en ellas que le provoca rechazo, como si se tratara de una verdad disfrazada.
Se inclina hacia el espejo. Sus propios ojos la observan con cansancio: ojeras, la piel algo apagada, el rastro aún visible del miedo y la confusión. Por un momento piensa en lo fácil que sería rendirse allí mismo y dejarse llevar por la inercia de ese lugar…
Pero no.
Aprieta los labios y vuelve a echarse agua en la cara. El frío le devuelve la claridad, barre los pensamientos espesos y la obliga a centrarse en lo que importa: salir.

**Cierre (todos los casos)**

Cierra el grifo. En el espejo, su cara sigue cansada, pero ya no parece tan frágil. Respira hondo una última vez y se dirige a la puerta.

**Enlace:** «Volver al hall».

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Entrada (todos los casos)**

Samantha empuja la puerta con el símbolo femenino grabado en la chapa metálica. El chirrido de las bisagras resuena demasiado fuerte en el pasillo vacío.
El interior la recibe con un aire frío y húmedo. Huele a lejía y a tuberías oxidadas, y la bombilla que hay sobre el espejo titubea con un zumbido que parece marcar el tiempo en pequeños latidos.
Se acerca al lavabo y abre el grifo. El metal, helado, cede con un quejido. El agua sale primero marrón, después clara. La recoge en las manos y se la echa a la cara. El frío le golpea la piel y arrastra, por un segundo, la niebla que tiene en la cabeza. Cierra los ojos. Inspira. Cuenta hasta tres. Exhala.

**Bloque A. Arañazo (`herida` del cap. 2 es sí)**

Al levantar la vista, el espejo le devuelve su imagen bajo la luz mortecina. Allí está, en su rostro: un pequeño arañazo, recuerdo del encuentro con aquella mujer en la tercera planta.
Samantha levanta la mano y lo roza con la yema de los dedos.
(text-colour:yellow)[Samantha:] —¿Qué demonios le pasaba a esa mujer…? Espero que no se infecte…
Se moja los dedos y se limpia la herida con cuidado. Le escuece apenas un segundo. El eco de las gotas repicando en la loza es lo único que suena en toda la estancia.

**Bloque B. Herida del cap. 2 (cuchillo del cap. 2 `utilizado` o `entregado`)**

Cuando se aparta el cabello del rostro con la palma mojada, descubre la marca en el antebrazo derecho. Es una línea fina, rojiza, apenas inflamada en los bordes, como el dibujo de algo que ha ocurrido hace poco. Samantha se queda inmóvil, y el sonido del agua parece quedarse en pausa. Busca en la memoria el instante en que pudo hacérsela. Recorre la última cadena de recuerdos (el ataque, la carrera, la puerta) y solo encuentra vértices borrosos, destellos sin continuidad.
(text-colour:yellow)[Samantha:] —¿Cuándo…? ¿Cuándo me he hecho esto?
Se pasa la mano por la piel, con cuidado, sin presionar. No hay dolor punzante, solo una ligera molestia que le recuerda que algo ha pasado y que, por alguna razón, su cabeza no lo guarda entero.

**Bloque C. Herida por herir a Marta (cuchillo del cap. 3 `usado` o `perdido`)**

*Si no se ha mostrado el bloque B:*
Al girar las manos bajo el chorro, la ve: la herida del antebrazo derecho. La que se le abrió cuando el cuchillo alcanzó a Marta. Fresca, idéntica a la que le hizo a ella.

*Si se ha mostrado el bloque B:*
Y, junto a esa, la otra. La que se le abrió cuando el cuchillo alcanzó a Marta. Fresca, idéntica a la que le hizo a ella.

*En los dos casos:*
De esa sí sabe cuándo apareció. Lo que no sabe es cómo. Nadie la tocó. Fue ella quien dio el golpe.
Pone el antebrazo bajo el grifo y deja que el agua fría se lleve el escozor. En el fondo del lavabo, el agua se tiñe un instante de rosa y vuelve a correr clara. La pregunta no se la lleva.

**Bloque D. Sangre en el filo (lleva el cuchillo y tiene sangre: cuchillo del cap. 3 `usado`, o `guardado` con el del cap. 2 `utilizado`)**

Entonces recuerda la hoja metida en la cintura del pantalón: el cuchillo que Cheshire le dio. Lo saca con un gesto mecánico. La sangre reseca del filo se ve más oscura bajo la luz mortecina. Huele a hierro. Un nudo le baja por la garganta. Lo sostiene un instante, sin mirar, sintiendo la textura fría del metal contra la base de los dedos.
Coge unas servilletas del dispensador y empieza a frotar la hoja con manos temblorosas, como si limpiarla pudiera borrar algo más que la sangre. El ruido del papel raspando el metal le resulta excesivo en la habitación silenciosa. Cada pasada es una pregunta sin respuesta.
Cuando termina, guarda el cuchillo en la cintura del pantalón con movimientos rápidos que pretenden ser tranquilos, y lo cubre con la camiseta, como si al ocultarlo pudiera ocultar también la sensación de vértigo que la invade. Deja las servilletas arrugadas en el borde del lavabo.

**Bloque E. Reflexión (ninguno de los bloques A a D; también UNKNOWN)**

Samantha se apoya en el lavabo con ambas manos. El mármol frío bajo la piel la ancla en el presente. Respira hondo y deja que la tensión de los últimos minutos se le escape poco a poco de los hombros. En algún lugar, una tubería gotea.
La conversación con el doctor Hartmann sigue dando vueltas en su cabeza, como un eco insistente. Sus palabras parecen tener sentido, pero hay algo en ellas que le provoca rechazo, como si se tratara de una verdad disfrazada.
Se inclina hacia el espejo. Sus propios ojos la observan con cansancio: ojeras, la piel algo apagada, el rastro aún visible del miedo y la confusión. Por un momento piensa en lo fácil que sería rendirse allí mismo y dejarse llevar por la inercia de ese lugar…
Pero no.
Aprieta los labios y vuelve a echarse agua en la cara. El frío le devuelve la claridad, barre los pensamientos espesos y la obliga a centrarse en lo que importa: salir.

**Cierre (todos los casos)**

Cierra el grifo. Las tuberías gorgotean un momento y callan. En el espejo, su cara sigue cansada, pero ya no parece tan frágil. Respira hondo una última vez y se dirige a la puerta.

**Enlace:** «Volver al hall».

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- Entrada: «El metal, helado, cede con un quejido» (tacto y sonido del grifo).
- Bloque A: «Le escuece apenas un segundo» (tacto, al limpiarse el arañazo).
- Bloque C: «En el fondo del lavabo, el agua se tiñe un instante de rosa y vuelve a correr clara» (vista; la herida es fresca, D-29; no explica nada).
- Bloque D: «Huele a hierro» (olor de la sangre reseca del filo).
- Bloque E: «En algún lugar, una tubería gotea» (sonido).
- Cierre: «Las tuberías gorgotean un momento y callan» (sonido, al cerrar el grifo).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
