# Borrador: fragmento 3 de la Verdad (el diario de Justin)

> **BORRADOR, NO ES CANON.** Sesión de brainstorming con el autor (rama `capitulo-5`, desde el 2026-12-24), T-214.
> Los hechos ya son canon (M-11, SAM-15, JUS-02, JUS-04, P-002 Parte 3). Aquí se prepara el texto, que será la base de la `narración` de las fichas.
> Cada apartado marca su estado: **ACORDADO** (lo ha dicho o aceptado el autor), **PROPUESTA** (idea de la IA sin confirmar) o **DUDA**.

## Lo que ya está decidido · ACORDADO (mensajes 20 y 21 de `diseno/_borrador-cap5.md`)

- **Forma:** diario de Justin, ~~firmado~~ con su nombre en la parte de atrás (F3-13). Es la primera vez que se lee su nombre. Primera persona y en pasado (EST-01: es un documento).
- **Qué cuenta, en orden:**
  1. Cómo dibujaba y las burlas de los otros chicos.
  2. Un día, una chica gótica se pone delante para defenderlo.
  3. Desde entonces la observa cada vez más, pero la rehúye cuando ella intenta acercarse.
  4. La cafetería: está distraído dibujando, el golpe de una bandeja, «¿Puedo sentarme aquí?». Él asiente. Ella se fija en el dibujo, él trata de ocultarlo, ella insiste y él se lo enseña. ¿Así es como la ve? Él, avergonzado: es la sensación que le transmitió al defenderlo. Ella se ríe: «Así que por eso me mirabas tanto».
- **Nunca dice que es Samantha.** Solo su aspecto, el de Cheshire (CHE-01, CHE-02): pelo negro con las puntas descoloridas, ojos azules con maquillaje oscuro, camiseta con una gran sonrisa, guantes hasta el codo, medias a rayas moradas y negras, botas altas. **Sin el llavero**, que aún no existía (CHE-16).
- **El dibujo:** ella con rasgos felinos, como un gato enfurecido que arquea la espalda (JUS-04). Es el del cap. 3.

## Límites

- Ninguna pista de la muerte de Justin ni de heridas (JUS-05), y nada de las cicatrices de ella: aún no las conoce (fragmento 5).
- Es una escena tierna entre adolescentes, sin nada más.
- Sin etiquetas clínicas (M-07). El acoso se cuenta por lo que hacen, no con la palabra «acoso».

## Estructura · PROPUESTA

Tres hojas, una por momento, como tres días del diario:
1. **«Hoy»:** los dibujos, las burlas, la chica que se pone delante. Termina en ella: no le dijo nada, ni siquiera le dio las gracias.
2. **Los días siguientes**, en entradas cortas: la dibuja, la mira, y se va cuando ella se acerca. Es el respiro, y tiene algo de humor.
3. **La cafetería.** Termina en la risa y en la firma.

*Porqué:* la hoja 2 hace que el «Así que por eso me mirabas tanto» tenga gracia, porque el lector ya lo ha visto mirar. *Dato que rima, sin subrayarlo:* que no le diera las gracias pesa cuando se sepa cuál fue su última palabra (SAM-16).

## Voz de Justin · PROPUESTA

Tímido y observador. Frases cortas, se corrige a sí mismo, se fija en lo que se dibujaría (líneas, sombras, manos) antes que en lo que siente. No se compadece. Tiene que sonar distinto de Hartmann (fragmentos 1 y 2) y del diario sin firma (fragmento 4).

## Dudas para el autor

- ~~**F3-1 · ¿Valen las tres hojas?**~~ **RESUELTA (2026-12-24):** el autor ha escrito las tres como estaban propuestas.
- **F3-2 · Cómo la llama.** El texto del autor lo cumple: «ella» y la etiqueta «Chica:», sin apodo. Recomendación: en este fragmento, solo «ella» o «la chica gótica», porque todavía no la conoce. El apodo «Cheshire» (D5-ao) nacería después y se decide con el fragmento 5.
- ~~**F3-3 · La firma.**~~ **SUSTITUIDA por F3-13.** Va firmado (autor, mensaje 21); con F3-10, su nombre solo se lee en la firma. El texto del autor no la incluye: se añade al final. Recomendación: «Justin», sin apellido, al final de la última hoja, para que el nombre sea lo último que se lee.
- ~~**F3-4 · La reacción al terminar.**~~ **ACORDADO (autor, 2026-12-24)** en lo que dice su texto (abajo, «Reacción al terminar»): Samantha repasa el nombre con los dedos; con Cheshire hay dos versiones, según tuvieran o no **las tres charlas** del cap. 4, y la respuesta es la misma, «¿Eso importa?».
  - **Técnica:** las charlas viajan en el código (`charlas_cap4`, 0 a 3). La reacción pide `_cheshire`, como la del fragmento 2, y una temporal nueva con las charlas, que define el capítulo: hay que añadirla a la tabla de `docs/VERDAD.md` §2 y a `tools/test_verdad.py`. Con 0, 1 o 2 charlas sale la segunda versión.
  - **ACORDADO (autor, 2026-12-24) · El cierre:** tras «¿Eso importa?», Samantha no contesta y Cheshire ya mira hacia otro lado. Sustituye al «Menudo cursi» propuesto antes, que sobra con esta respuesta.
  - **ACORDADO (autor, 2026-12-24) · Sin Cheshire:** «¿Es… ella?», después de repasar el nombre. Nunca piensa en sí misma (C5).

- ~~**F3-5**~~ **ACORDADO (autor, 2026-12-24):** tras «No me salían las palabras», se añade «Ni siquiera le di las gracias», dicho de pasada.
- ~~**F3-6 · El aspecto de la chica.**~~ **ACORDADO (autor, 2026-12-24).** El texto da el pelo oscuro, la camiseta negra, el pantalón vaquero corto y las medias a rayas. Se suman la **sonrisa de la camiseta** y los **guantes hasta el codo** (CHE-02), que son lo que más señala a Cheshire. Los ojos, para la cafetería, cuando la tiene cerca.
- ~~**F3-7 · Los dibujos, rotos o pisoteados.**~~ **ACORDADO (autor, 2026-12-24).** Aquí se los rompen; JUS-04 dice que se los pisotearon. El cuaderno cae a sus pies, uno lo pisa y otro lo coge y rompe los dibujos. Así caben las dos cosas y no cambia el canon.

- ~~**F3-8 · Que huya más de una vez.**~~ **ACORDADO (autor, 2026-12-24).** La hoja 2 cuenta una sola huida, y JUS-04 dice que la rehuía. La hoja se cierra con «No fue la única vez».
- ~~**F3-9 · Qué es lo que no consigue plasmar.**~~ **ACORDADO (autor, 2026-12-24).** No se dice en la hoja 2 y se paga en la 3: son **los ojos**. En la cafetería la tiene cerca por primera vez y los ve bien (azules, con maquillaje oscuro: CHE-01).

- **F3-13 · El nombre, en la parte de atrás. ACORDADO (autor, 2026-12-25; sustituye a F3-3):** «quitar la firma del contenido y dejarlo en la reaccion, como un nombre en la parte de atras del diario que Samantha vea cuando lo ha cerrado, quien no lo lea entero no sabra de quien es». La hoja 3 termina en «Así que por eso me mirabas tanto». El soporte no puede enseñar la parte de atrás ni decir que hay un nombre.
  - **ACORDADO (autor, 2026-12-25) · Texto común de la reacción:** «Samantha cierra el diario. Al darle la vuelta, ve un nombre escrito a lápiz en la parte de atrás, en una esquina: Justin. Lo repasa con la yema de los dedos, despacio, letra a letra; el trazo ha dejado un surco leve en la tapa. No le dice nada y, sin embargo, le cuesta apartar la mano.»
  - **ACORDADO (autor, 2026-12-25) · Sin Cheshire** (el diario ya está cerrado): «Vuelve a abrirlo y busca, con un crujido de hojas, a la chica de las puntas descoloridas y los guantes hasta el codo.»
- ~~**F3-10 · La etiqueta «Justin:» en su frase.**~~ **ACORDADO (autor, 2026-12-24).** Es la primera vez que se leería su nombre, a mitad de la escena, y gasta la firma (F3-3). Se usa la etiqueta **«Yo:»**, en su color.
- ~~**F3-11 · Los ojos (paga F3-9).**~~ **ACORDADO (autor, 2026-12-24).** El texto ya los describe de cerca. Se añade detrás «Eso era lo que le faltaba al dibujo».
- ~~**F3-12 · La bandeja.**~~ **ACORDADO (autor, 2026-12-24).** El texto dice «un pequeño golpe en la mesa». Queda: «el golpe de una bandeja contra la mesa», como en JUS-04.

## Notas de editor sobre la hoja 3 · PROPUESTA (para preparacion-pasaje)

- **Funciona:** «nadie se mete contigo si no saben que estás ahí»; que ella se siente porque está todo lleno; que se acerque poco a poco; la cola y las orejas, que son las del dibujo del cap. 3 (`shared/comun/dibujo.twee` y su imagen); la risa. No le da las gracias tampoco aquí, y no se señala.
- **Los rasgos, repartidos:** en la hoja 1, de un vistazo (la sonrisa de la camiseta, los guantes, las medias); aquí, de cerca (las puntas descoloridas, los ojos, el gato de la camiseta). Que no parezca una lista.
- **«Negué con la cabeza»** responde a «¿te importa?», así que es un sí. JUS-04 no cambia.
- **«Es solo una representación»** suena a adulto. Propuesta: «Es… es lo que… lo que transmitías aquella vez… cuando te enfrentaste a esos abusones…».
- **Repeticiones:** «como de costumbre… como siempre… siempre»; «pequeño golpe… pequeño sobresalto»; «Esperaba que se enfadara» después de «Su voz no parecía enfadada»: con una basta.
- **Correcciones:** «Alce», «mire», «aparte», «observo», «parpadeo» → «Alcé», «miré», «aparté», «observó», «parpadeó»; «y y»; mayúscula al empezar las preguntas; punto final.

## Notas de editor sobre la hoja 2 · PROPUESTA (para preparacion-pasaje)

- **Funciona:** «mis manos se movían solas»; que la mire porque el dibujo no le sale, y no porque sí; que ella regañe a sus amigas; que sea corta. Que se ajuste la sudadera y salga andando sin mirar es el mismo gesto del cap. 3 y del epílogo del cap. 4 (JUS-01, D4-34): no se subraya.
- **Repeticiones:** «los días siguientes… aquel día» y «no podía dejar… no podía evitarlo». Con una de cada basta.
- **Correcciones:** «Escucha» → «Escuché»; «murmuros» → «murmullos»; «como ella reprochaba a sus amigas por ello» → «cómo ella regañaba a sus amigas»; «final del clase» → «final de la clase»; «No supe reaccionar solo aparté» → «No supe reaccionar; solo aparté»; «hacia mi» → «hacia mí».

## Notas de editor sobre la hoja 1 · PROPUESTA (para preparacion-pasaje)

- **Funciona:** el tono de quien no se queja («habría sido soportable»); el gato enfurecido, que siembra el dibujo de la cafetería; que ella le devuelva el cuaderno y le pida perdón por las hojas rotas; las dos amigas (SAM-15).
- **Rima con el fragmento 2, sin subrayarla:** allí Samantha tiende la mano a Sara y la rechazan; aquí vuelve a tenderla, y él la acepta sin poder hablar.
- **Una sola imagen animal:** «una fiera a punto de saltar contra su presa» y «un gato enfurecido» van seguidas y se restan fuerza. Quedarse con el gato y con la espalda arqueada (JUS-04).
- **«Mi propia integridad»** suena a informe: «ahora también iban a por mí».
- **Recortar el principio:** «no sé cómo empezó», «ni podría decir por qué» y «no lo sé» repiten la duda. Con una basta.
- **Correcciones:** «incapie» → «ponían más empeño» («hincapié» es insistir con palabras); «delante mía» → «delante de mí»; «irnconta» → «ir contra»; «ya no era solo mis cosas» → «ya no eran solo mis cosas»; «cuando pasan» → «cuando pasaban»; «apunto» → «a punto»; «esos solo les hacía» → «eso solo les hacía».

## Texto del autor

### Hoja 1 · La defensa (literal, 2026-12-24)

"No sé cómo empezó. Ni tampoco podría decir por qué. Supongo que como siempre fui alguien escuálido, poco dado a los deportes, más pálido de lo normal, tal vez, eso hiciera que acabara distanciándome de los demás niños de mi edad. 
Siempre me gustaron más las artes que los deportes. Desde que puedo hacer memoria siempre he tenido un cuaderno de dibujo en mis manos. Siempre me gustó dibujar, me ayuda a despejarme. Cualquier cosa me vale, un paisaje, un animal o personas. 
De alguna manera, eso parecía molestar aún más que el hecho de no practicar deportes, o salir con las bicis por la ciudad... No lo sé, pero un día de repente un grupo de chicos decidieron quitarme mi cuaderno, lo escondían por el colegio. O mi mochila. Cualquier cosa les valía... Así es como empezó, si solo hubiera sido eso, habría sido soportable, pero cuando comenzó el instituto... 
Se volvió una pesadilla. Ya no era solo mis cosas, ahora también les divertía irnconta mi propia integridad. Me empujaban cuando pasan por mi lado, me ponían la zancadilla cuando pasaba. El resto se reía, entonces los demás ponían más incapie en sus acciones.
Así pasaron los primeros años de instituto. Los peores años de mi vida... y así habrían seguido de no ser por ella. Un día mientras caminaba por el pasillo tropecé con el pie de uno de aquellos chicos que solo buscaba impresionar chicas. Caí de bruces contra el suelo. Mi cuaderno salió disparado hasta sus pies. Uno de ellos lo cogió y empezó a romper mis dibujos. Me levanté, les supliqué que pararan, pero esos solo les hacía más gracia, entonces escuché su voz. Cualquiera la habría escuchado. Una figura se colocó delante mía
Chica: ¡Ya está bien! ¿Qué demonios creéis que estáis haciendo?
Los chicos comenzaron a reírse. Incluso uno de ellos intentó empujarla, pero lejos de achantarse, ella respondió al empujon. El chico chocó contra las taquillas. La chica aunque era más pequeña en estatura su postura corporal la hacía parecer una fiera apunto de saltar contra su presa. Su pelo oscuro, su camiseta negra, pantalón vaquero corto con una medias a rayas. Desde mi perspectiva parecía un gato enfurecido. Los chicos que estaban al lado dieron un paso atrás. Ella dio un paso hacia ellos y le arrebató el cuaderno de las manos
Chica: Y más os vale no volver a molestar a los demás!
Luego se volvió hasta mi, se agachó para ofrecerme el cuaderno
Chica: Toma, siento que te hayan roto algunas hojas...
No me salían las palabras. Ella se incorporó de nuevo cuando otras dos chicas se acercaron. Ella les sonrió mientras hacía gestos de que no había sido nada y se fueron las tres por el pasillo."

### Hoja 2 · Los días siguientes (literal, 2026-12-24)

"Los días siguientes no podía dejar de pensar en aquel día. Cada vez que tenía una hoja delante no podía evitarlo, mis manos se movían solas dibujando aquella figura felina. Pero había algo que no conseguía plasmar. Así que me fijé cada vez más en ella. En clase, en los pasillos, cualquier lugar donde nos cruzáramos. No era ni siquiera consciente de que la observaba hasta que un día sus amigas me pillaron mirando. Al menos me di cuenta cuando las vi señalarme mientras murmuraban. Ella se giró hacia mí. No supe reaccionar solo aparté la mirada. Escucha las risas entre murmuros, pero también como ella reprochaba a sus amigas por ello. Cuando sonó el timbre que marcaba el final del clase, ella se levantó y se acercó hacia mi. Me entró el pánico, nunca había sabido cómo relacionarme con los demás, solo me ajusté la sudadera cogí mis cuadernos y salí andando sin mirar."

### Hoja 3 · La cafetería (literal, 2026-12-24)

"El día había sido normal, como de costumbre. Sin darme cuenta me encontraba como siempre en la cafetería apartado en una mesa, nadie se mete contigo si no saben que estás ahí, por eso siempre buscaba la mesa más apartada. Estaba totalmente inmerso en mi cuaderno cuando un pequeño golpe en la mesa me hizo dar un pequeño sobresalto.
Chica: ¿puedo sentarme aquí?
Alce la vista y allí estaba. Era ella. La misma chica, tenía su pelo negro que terminaba en unas puntas descoloridas sobre sus hombros, unos guantes que cubrían los brazos hasta los codos, una camiseta sin mangas con un dibujo de un gato sonriendo. 
Chica: Perdón... pero es que está todo lleno... ¿te importa?
Repitió la pregunta, mire alrededor y estaba en lo cierto, la cafetería estaba a rebosar. Negué con la cabeza. Ella me sonrió mientras se sentaba. No nos dijimos nada. Ella se puso a comer aunque pude notar que me miraba, trataba de evitar su mirada, mientras seguía con mi dibujo. Entonces de nuevo escuché su voz.
Chica: ¿puedo ver alguno de tus dibujos?
De nuevo me sobresalté. Estaba un poco más cerca mientras lo preguntaba y me miraba con unos ojos azules que parecían más grandes debido al maquillaje gótico que decoraba su rostro. Me pudo el nerviosismo, me incliné sobre el dibujo, pero aquello solo despertó más su curiosidad. Se acercó hasta que nuestros brazos se tocaron
Chica: Por favor, déjame verlos.
Entonces me aparte y y le dejé. Ella cogió la hoja y la observo. Frunció el ceño por un momento.
Chica: ¿se supone que soy yo? Parezco... ¿un gato? ¡Incluso has dibujado una cola! ¡Y las orejas!
Quise disculparme, pero entonces vi su cara muy cerca de la mía
Chica: ¿así es como me ves?
Su voz no parecía enfadada
Justin: Es... es solo una representación... de... de lo que transmitías aquella vez... cuando te enfrentaste a aquellos abusones... 
Esperaba que se enfadara, pero en su lugar me miró unos segundos parpadeo, luego miró el dibujo. Y se echó a reír.
Chica: Así que por eso me mirabas tanto"

### Reacción al terminar (literal, 2026-12-24)

"Me gusta que Samantha aparte de mirar el nombre, lo repase con sus dedos.

Y en la de reacción con Cheshire, si tuvieron las tres charlas en el capítulo anterior Smanathan diga "él es quien hizo el dibujo entonces verdad?"
Cheshire la mira parpadeando un par de veces, luego mira el diario, y de nuevo a Samantha. "Eso importa?"
Y si no tuvieron las charlas, Samantha pregunté si el diario habla de ella y quién es el chico. La respuesta de Cheshire puede ser la misma"

### Reacción al terminar · texto montado, aceptado por el autor (2026-12-24)

Con el texto del autor y las frases propuestas por la IA para unirlo.

**Siempre** (cambiado después: F3-13)
Samantha se queda mirando la firma. Justin. Repasa el nombre con la yema de los dedos, despacio, letra a letra. No le dice nada y, sin embargo, le cuesta apartar la mano.

**Con Cheshire, si tuvieron las tres charlas**
Samantha: —Él es quien hizo el dibujo, entonces, ¿verdad?

**Con Cheshire, si no las tuvieron todas**
Samantha: —¿Habla de ti? —Levanta el diario—. ¿Quién es este chico?

**La respuesta, igual en las dos**
Cheshire la mira y parpadea un par de veces. Luego mira el diario, y de nuevo a Samantha.
Cheshire: —¿Eso importa?
Samantha no sabe qué contestar. Cheshire ya está mirando hacia otro lado.

**Sin Cheshire**
Vuelve atrás, a la chica de las puntas descoloridas y los guantes hasta el codo.
Samantha: —¿Es… ella?

## Hojas pulidas · ACORDADO (autor, 2026-12-25; T-216)

El texto literal del autor con los retoques aceptados (F3-5 a F3-12) y las notas de editor aplicadas. Ya está en la `narración` de las fichas, que es la versión que manda. **Sin cabecera** (ACORDADO, autor, 2026-12-24).

### Hoja 1, pulida

No sé cómo empezó. Supongo que, como siempre fui alguien escuálido, poco dado a los deportes y más pálido de lo normal, acabé distanciándome de los demás niños de mi edad.
Siempre me gustaron más las artes. Desde que puedo hacer memoria he tenido un cuaderno de dibujo en las manos. Dibujar me ayuda a despejarme. Cualquier cosa me vale: un paisaje, un animal, una persona.
De alguna manera, eso parecía molestar aún más que el hecho de no practicar deportes o no salir con las bicis por la ciudad. Un día, de repente, un grupo de chicos decidió quitarme el cuaderno. Lo escondían por el colegio. O la mochila. Cualquier cosa les valía… Si solo hubiera sido eso, habría sido soportable. Pero entonces comenzó el instituto.
Se volvió una pesadilla. Ya no eran solo mis cosas: ahora también iban a por mí. Me empujaban al pasar por mi lado, me ponían la zancadilla. El resto se reía, y entonces ellos ponían más empeño.
Así pasaron los primeros años de instituto. Los peores años de mi vida… Y así habrían seguido de no ser por ella.
Un día, mientras caminaba por el pasillo, tropecé con el pie de uno de aquellos chicos, que solo buscaba impresionar a las chicas. Caí de bruces contra el suelo. Mi cuaderno salió disparado hasta sus pies. Uno lo pisó. Otro lo cogió y empezó a romper mis dibujos. Me levanté y les supliqué que pararan, pero eso solo les hacía más gracia. Entonces escuché su voz. Cualquiera la habría escuchado. Una figura se colocó delante de mí.

Chica: —¡Ya está bien! ¿Qué demonios creéis que estáis haciendo?

Los chicos comenzaron a reírse. Uno de ellos incluso intentó empujarla, pero, lejos de achantarse, ella respondió al empujón. El chico chocó contra las taquillas. Ella era más pequeña que cualquiera de ellos. El pelo oscuro, una camiseta negra con una gran sonrisa, guantes hasta el codo, un pantalón vaquero corto y medias a rayas. Desde donde yo estaba, parecía un gato enfurecido, con la espalda arqueada. Los que estaban al lado dieron un paso atrás. Ella dio un paso hacia ellos y les arrebató el cuaderno de las manos.

Chica: —¡Y más os vale no volver a molestar a los demás!

Luego se volvió hacia mí y se agachó para ofrecerme el cuaderno.

Chica: —Toma. Siento que te hayan roto algunas hojas…

No me salían las palabras. Ni siquiera le di las gracias. Ella se incorporó cuando otras dos chicas se acercaron. Les sonrió, haciendo gestos de que no había sido nada, y se fueron las tres por el pasillo.

### Hoja 2, pulida

Los días siguientes no pude dejar de pensar en ella. Cada vez que tenía una hoja delante, mis manos se movían solas, dibujando aquella figura felina. Pero había algo que no conseguía plasmar. Así que me fijé cada vez más en ella. En clase, en los pasillos, en cualquier lugar donde nos cruzáramos.
No era ni siquiera consciente de que la observaba, hasta que un día sus amigas me pillaron mirando. Me di cuenta cuando las vi señalarme mientras murmuraban. Ella se giró hacia mí. No supe reaccionar; solo aparté la mirada. Escuché las risas entre murmullos, pero también cómo ella regañaba a sus amigas.
Cuando sonó el timbre que marcaba el final de la clase, ella se levantó y se acercó hacia mí. Me entró el pánico. Nunca había sabido cómo relacionarme con los demás. Solo me ajusté la sudadera, cogí mis cuadernos y salí andando sin mirar.
No fue la única vez.

### Hoja 3, pulida

El día había sido normal. Estaba en la cafetería, en la mesa más apartada, como siempre. Nadie se mete contigo si no saben que estás ahí. Estaba totalmente inmerso en mi cuaderno cuando el golpe de una bandeja contra la mesa me sobresaltó.

Chica: —¿Puedo sentarme aquí?

Alcé la vista y allí estaba. Era ella. El pelo negro le terminaba en unas puntas descoloridas sobre los hombros. Llevaba los mismos guantes hasta los codos y una camiseta sin mangas con un gato que sonreía.

Chica: —Perdón… pero es que está todo lleno… ¿Te importa?

Miré alrededor. Estaba en lo cierto: la cafetería estaba a rebosar. Negué con la cabeza. Ella me sonrió mientras se sentaba. No nos dijimos nada. Se puso a comer, aunque pude notar que me miraba. Yo trataba de evitar su mirada y seguía con mi dibujo. Entonces, de nuevo, escuché su voz.

Chica: —¿Puedo ver alguno de tus dibujos?

Estaba un poco más cerca, y me miraba con unos ojos azules que parecían más grandes debido al maquillaje oscuro. Eso era lo que le faltaba al dibujo. Me pudo el nerviosismo y me incliné sobre la hoja, pero aquello solo despertó más su curiosidad. Se acercó hasta que nuestros brazos se tocaron.

Chica: —Por favor, déjame verlos.

Me aparté y la dejé. Ella cogió la hoja y la observó. Frunció el ceño por un momento.

Chica: —¿Se supone que soy yo? Parezco… ¿un gato? ¡Incluso has dibujado una cola! ¡Y las orejas!

Quise disculparme, pero entonces vi su cara muy cerca de la mía.

Chica: —¿Así es como me ves?

Su voz no parecía enfadada.

Yo: —Es… es lo que… lo que transmitías aquella vez… cuando te enfrentaste a aquellos abusones…

Me miró unos segundos. Parpadeó. Luego miró el dibujo. Y se echó a reír.

Chica: —Así que por eso me mirabas tanto.
