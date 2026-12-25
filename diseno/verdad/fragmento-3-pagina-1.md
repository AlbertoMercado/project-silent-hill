---
id: verdad/3/pagina/1
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/3/pagina/1
aprobacion: 2026-12-25
tipo: fragmento
personajes: [justin]
lugares: []
lee_estado: []
escribe_estado: []
salidas: []
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-214, 2026-12-24). Pasaje: «_frag/verdad/3/pagina/1», en shared/verdad/fragmento-3.twee (lo escribe implementacion).
De docs/VERDAD.md: el lector común (shared/logic/verdad.twee) pagina, decide «completo» (llegar a la hoja 3) y suma la Verdad: la hoja no lee ni escribe estado.
Canon: M-11, P-002 Parte 3, SAM-15, JUS-02, JUS-04, CHE-01, CHE-02; P2; N8 (bible/control-calidad.md).
Texto del autor, retoques aceptados (F3-1, F3-5, F3-6, F3-7) y notas de editor: diseno/verdad/_borrador-fragmento-3.md, «Hoja 1».
El marco (encontrar el diario y abrirlo) es del soporte de cada capítulo, no de esta hoja; el soporte no puede decir de quién es ni que hay un nombre detrás: se ve al cerrarlo, en la reacción (F3-13).
Siguiente paso: preparacion-pasaje («Narración», T-216). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Justin cuenta en su diario cómo dibujaba, cómo empezaron las burlas y el día en que una chica gótica se puso delante para defenderlo.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es una página del **diario de Justin**: primera persona y en pasado (EST-01: documento). Contenedor `<div class="pagina-libro">`, como en los fragmentos 1 y 2.
- **Sin cabecera** en ninguna de las tres hojas (autor, 2026-12-24).
- Siempre fue escuálido, pálido y poco dado a los deportes; eso lo distanció de los niños de su edad. Siempre ha llevado encima un cuaderno de dibujo: dibuja paisajes, animales o personas, y lo despeja.
- En el colegio, un grupo de chicos le escondía el cuaderno y la mochila. Habría sido soportable. En el **instituto** se volvió una pesadilla: empujones, zancadillas y las risas del resto. Los primeros años fueron los peores de su vida, hasta que llegó ella.
- Un día, en el pasillo, tropieza con el pie de uno de los chicos y cae de bruces. El cuaderno sale disparado hasta sus pies: **uno lo pisa y otro lo coge y rompe los dibujos** (F3-7, JUS-04). Él les suplica que paren y se ríen más.
- Una voz, y una figura que se coloca delante de él: «¡Ya está bien! ¿Qué demonios creéis que estáis haciendo?». Uno intenta empujarla; ella responde al empujón y el chico choca contra las taquillas.
- **Su aspecto, de un vistazo** (F3-6): más pequeña de estatura, pelo oscuro, camiseta negra **con una gran sonrisa**, **guantes hasta el codo**, pantalón vaquero corto y medias a rayas.
- A él le parece **un gato enfurecido** que arquea la espalda (JUS-04): es la siembra del dibujo.
- Los demás retroceden. Ella les quita el cuaderno: «Y más os vale no volver a molestar a los demás». Se agacha y se lo ofrece: siente que le hayan roto algunas hojas.
- A él no le salen las palabras. **«Ni siquiera le di las gracias»**, dicho de pasada (F3-5). Llegan otras dos chicas, ella les sonríe, quitándole importancia, y se van las tres por el pasillo.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Los del texto del autor (borrador): las bicis por la ciudad, los chicos que buscan impresionar a las chicas.

## Prohibido
- Decir o insinuar que la chica es Samantha, o llamarla «Samantha» o «Cheshire»: solo «ella», «la chica» y la etiqueta `Chica:` (P2, F3-2).
- El **llavero** (CHE-16) y el mechón rosa: aún no existen.
- Las cicatrices de ella y lo que tapan los guantes; cualquier pista de heridas o de la muerte de Justin (JUS-05, N8).
- La palabra «acoso» y las etiquetas clínicas (M-07): se cuenta lo que hacen.
- Señalar que las gracias importan, o la rima con la mano tendida a Sara (fragmento 2).
- Adelantar las hojas 2 y 3: los ojos, el dibujo de ella, la cafetería.
- Enlaces o macros de estado: la navegación es del lector y el cierre, del capítulo.

## Tono
Tímido y observador. Se fija en lo que dibujaría antes que en lo que siente, y no se compadece (voz: PROPUESTA del borrador). Tiene que sonar distinto de Hartmann. El principio, resignado y sin queja; la defensa, viva y rápida.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna. Forma fija (M-11): el mismo texto en cualquier capítulo que muestre el fragmento 3.

## Narración
<!-- Texto del autor (2026-12-24, `diseno/verdad/_borrador-fragmento-3.md`), preparado en T-216 con los retoques F3-5 a F3-7, las notas de editor y la ortografía. Versión pulida aprobada por él (2026-12-25). Sin cabecera (autor).
Etiquetas: `Chica:` en morado, el color de Cheshire, como antes de presentarse (bible/estilo.md).
Texto plano: la implementación lo traduce a Harlowe. -->
<div class="pagina-libro">
No sé cómo empezó. Supongo que, como siempre fui alguien escuálido, poco dado a los deportes y más pálido de lo normal, acabé distanciándome de los demás niños de mi edad.
Siempre me gustaron más las artes. Desde que puedo hacer memoria he tenido un cuaderno de dibujo en las manos. Dibujar me ayuda a despejarme. Cualquier cosa me vale: un paisaje, un animal, una persona.
De alguna manera, eso parecía molestar aún más que el hecho de no practicar deportes o no salir con las bicis por la ciudad. Un día, de repente, un grupo de chicos decidió quitarme el cuaderno. Lo escondían por el colegio. O la mochila. Cualquier cosa les valía… Si solo hubiera sido eso, habría sido soportable. Pero entonces comenzó el instituto.
Se volvió una pesadilla. Ya no eran solo mis cosas: ahora también iban a por mí. Me empujaban al pasar por mi lado, me ponían la zancadilla. El resto se reía, y entonces ellos ponían más empeño.
Así pasaron los primeros años de instituto. Los peores años de mi vida… Y así habrían seguido de no ser por ella.
Un día, mientras caminaba por el pasillo, tropecé con el pie de uno de aquellos chicos, que solo buscaba impresionar a las chicas. Caí de bruces contra el suelo. Mi cuaderno salió disparado hasta sus pies. Uno lo pisó. Otro lo cogió y empezó a romper mis dibujos. Me levanté y les supliqué que pararan, pero eso solo les hacía más gracia. Entonces escuché su voz. Cualquiera la habría escuchado. Una figura se colocó delante de mí.

(text-colour:purple)[Chica:] —¡Ya está bien! ¿Qué demonios creéis que estáis haciendo?

Los chicos comenzaron a reírse. Uno de ellos incluso intentó empujarla, pero, lejos de achantarse, ella respondió al empujón. El chico chocó contra las taquillas. Ella era más pequeña que cualquiera de ellos. El pelo oscuro, una camiseta negra con una gran sonrisa, guantes hasta el codo, un pantalón vaquero corto y medias a rayas. Desde donde yo estaba, parecía un gato enfurecido, con la espalda arqueada. Los que estaban al lado dieron un paso atrás. Ella dio un paso hacia ellos y les arrebató el cuaderno de las manos.

(text-colour:purple)[Chica:] —¡Y más os vale no volver a molestar a los demás!

Luego se volvió hacia mí y se agachó para ofrecerme el cuaderno.

(text-colour:purple)[Chica:] —Toma. Siento que te hayan roto algunas hojas…

No me salían las palabras. Ni siquiera le di las gracias. Ella se incorporó cuando otras dos chicas se acercaron. Les sonrió, haciendo gestos de que no había sido nada, y se fueron las tres por el pasillo.
</div>

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<div class="pagina-libro">
No sé cómo empezó. Supongo que, como siempre fui alguien escuálido, poco dado a los deportes y más pálido de lo normal, acabé distanciándome de los demás niños de mi edad.
Siempre me gustaron más las artes. Desde que puedo hacer memoria he tenido un cuaderno de dibujo en las manos. Dibujar me ayuda a despejarme; me basta con el ruido del lápiz sobre el papel. Cualquier cosa me vale: un paisaje, un animal, una persona.
De alguna manera, eso parecía molestar aún más que el hecho de no practicar deportes o no salir con las bicis por la ciudad. Un día, de repente, un grupo de chicos decidió quitarme el cuaderno. Lo escondían por el colegio. O la mochila. Cualquier cosa les valía… Si solo hubiera sido eso, habría sido soportable. Pero entonces comenzó el instituto.
Se volvió una pesadilla. Ya no eran solo mis cosas: ahora también iban a por mí. Me empujaban al pasar por mi lado, me ponían la zancadilla. El resto se reía, y entonces ellos ponían más empeño.
Así pasaron los primeros años de instituto. Los peores años de mi vida… Y así habrían seguido de no ser por ella.
Un día, mientras caminaba por el pasillo, tropecé con el pie de uno de aquellos chicos, que solo buscaba impresionar a las chicas. Caí de bruces contra el suelo, que estaba helado. Mi cuaderno salió disparado hasta sus pies. Uno lo pisó. Otro lo cogió y empezó a romper mis dibujos. Todavía me acuerdo del ruido que hacía el papel. Me levanté y les supliqué que pararan, pero eso solo les hacía más gracia. Entonces escuché su voz. Cualquiera la habría escuchado. Una figura se colocó delante de mí.

(text-colour:purple)[Chica:] —¡Ya está bien! ¿Qué demonios creéis que estáis haciendo?

Los chicos comenzaron a reírse. Uno de ellos incluso intentó empujarla, pero, lejos de achantarse, ella respondió al empujón. El chico chocó contra las taquillas, y la chapa retumbó por todo el pasillo. Ella era más pequeña que cualquiera de ellos. El pelo oscuro, una camiseta negra con una gran sonrisa, guantes hasta el codo, un pantalón vaquero corto y medias a rayas. Desde donde yo estaba, parecía un gato enfurecido, con la espalda arqueada. Los que estaban al lado dieron un paso atrás. Ella dio un paso hacia ellos y les arrebató el cuaderno de las manos.

(text-colour:purple)[Chica:] —¡Y más os vale no volver a molestar a los demás!

Luego se volvió hacia mí y se agachó para ofrecerme el cuaderno.

(text-colour:purple)[Chica:] —Toma. Siento que te hayan roto algunas hojas…

No me salían las palabras. Ni siquiera le di las gracias. Ella se incorporó cuando otras dos chicas se acercaron. Les sonrió, haciendo gestos de que no había sido nada, y se fueron las tres por el pasillo.
</div>

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «me basta con el ruido del lápiz sobre el papel» (sonido).
- «que estaba helado», el suelo del pasillo (tacto).
- «Todavía me acuerdo del ruido que hacía el papel», al romperle los dibujos (sonido; no dice lo que sintió, lo deja ver).
- «y la chapa retumbó por todo el pasillo», el golpe contra las taquillas (sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
