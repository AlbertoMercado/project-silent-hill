# Esquema del capítulo 3 (texto literal del autor)

> **NO ES UNA FICHA.** Ubicación PROVISIONAL: el autor pidió `diseno/cap3/esquema-autor.md`, pero las
> comprobaciones (`comprobar_ficha.py`, `comprobar_rol.py`) aún no admiten esa ruta (T-021, arquitectura).
> Por decisión del autor (2026-11-08) vive aquí con prefijo `_` hasta que se cierre T-021; entonces se
> mueve con `git mv` a `diseno/cap3/esquema-autor.md`.

> Guardado sin cambios el 2026-11-08 al empezar T-002 (rol diseno-capitulos). Es la referencia de la
> que parte `diseno/cap3/diseno.md`. No se edita: si el autor cambia algo, la decisión se escribe en
> `diseno.md`, y si el autor entrega una versión nueva del esquema, se añade debajo con fecha.

---

Lo primero es que el capitulo debe empezar con un pequeño pasaje de ruptura de 4º pared, similar a como acaban los capitulos 1 y 2. En este pasaje aparecera Cheshire pidiendo una “clave” (que seria la palabra clave recibida tras acabar el capitulo 2). El jugador/lector/usuario debe introducir la clave en un cajon de texto.
Si la palabra clave es correcto → Cheshire sonrie dando paso al inicio del capitulo
Si la palabra clave no es correcta → Cheshire mostrara un pequeño enfado e irritabilidad, y se quedara esperando de nuevo una nueva entrada.

Lo segundo es que a partir de este capitulo hay que mantener una especie de HUD que por un lado muestre la “Cordura”, que sera la representacion de la vida del personaje. Los niveles de cordura que tenemos seran los siguientes
- Tranquila (Verde) 
- Incomoda (Amarillo)
- Neviosa (Naranja)
- Panico (Rojo)

Transformado a números seria: Tranquila (4) → Incomoda (3) → Nerviosa (2) → Panico (1).
La “Cordura” nunca puede ser mayor de 4. Y si baja de 1. Entonces la partida entrara en un “Game Over”, Samantha ha colapsado, y no aguanta mas la presión y la ansiedad. Si esto ocurre se debe mostrar una escena de Samantha en la esquina de su habitación con la mirada perdida, el pelo desordenado y ataviada con una camisa de fuerza, con pequeños tics en el rostro, como un pequeño movimiento de parpadeo incontrolado. Se describe la habitaciín, y luego que a traves del pequeño rectangulo observa al otro lado en el pasillo, el Doctor Samuel Hartman. Da un pequeño suspiro y se aleja mientras dice “Lo siento, Sam…” y el texto acaba con las palabras “GAME OVER”, similar a como acaban los capitulos 1 y 2.

Otra cosa, es que también a partir de este capitulo se debe “gestionar” de manera simple un pequeño inventario. Deberá aparecer diferentes objetos que Samantha puede recoger o no, como por ejemplo el cuchillo si al final del capitulo 2. Algunos objetos podran generar alguna linea en las decisiones de pasajes, que conlleve a verlo o utilizarlo. Habra que especificar en que pasajes y que objeto.

El capitulo comienza con Samantha en mitad del hall principal tras la sesion con el doctor Hartman al final del capitulo 2. Alli es increpada por la Enfermera Marta, diciendo que se vaya a su habitación y deje de molestar.
Desde ese momento Samantha debe elegir a donde ir.. Los posibles destinos que tiene son:
- Ir a la puerta principal
- Ir a los aseos
- Ir a la cafeteria
- Ir a la biblioteca

Ademas un apunte mas, si Samantha pidio ayuda a Cheshire en el capitulo 2 para distraer a Marta, debe aparecer un pequeño parrafo mas antes de las opciones donde si Samantha mira a las escaleras, ve escondida detras de ellas a Cheshire sonriendo y haciendola señas para acercarse de manera complice.

Si Cheshire aparece en las escaleras, pero Samantha elije cualquier opcion que no sea esa, entonces para siguientes posibilidades de explorar las escaleras Cheshire ya no estara alli.

Puerta Principal
Samantha se acerca a la uerta principal solo para encontrarsela cerrada. Mientras se frustra y maldice, un destello le parece ver desde el otro lado de la recepcion. Desde aqui se puede ir a cualquiera de los otros pasajes (si sigue disponible) y ademas desbloquear un pasaje nuevo:
- Asomarse a la recepcion.

Si Samantha vuelve a este pasaje sin la llave para la puerta simplemente se la seguira encontrando cerrada y soltara un pequeño suspiro mientras tira frustrada del picaporte inútilmente.
Cuando Samantha llegue a este pasaje con la llave, utilizara la llave directamente y abrira la puerta saliendo del lugar dando un ultimo vistazo al sitio antes de salir. Si al dar este vistazo Samantha se ha cruzado en el capitulo anterior con la extraña mujer de la planta 3, entonces al fijarse en las escaleras, le parecera ver un destello azulado que acompaña a una extraña figura que baja a cuatro patas por las escaleras y la mira fijamente. Samantha sale del lugar con la inquietud de esos ojos persiguienda.
Esto llevara al pasaje epilogo (similar al capitulo 1 y 2)  que sera el final del capitulo

Aseos
Es un pequeño pasaje que sirve para “tomar aire”. En este pasaje principalmente Samantha toma un poco de aire y se echa algo de agua en la cara. Lo que permite que la Cordura suba un nivel (si no esta ya al maximo!)
Ademas los acontecimientos cambiaran en funcion de lo que hubiera ocurrido en el capitulo 2
- Si Samantha no se defendio de la mujer de la tercera planta → Al mirarse en el espejo vera un pequeño arañazo en su cara y se preguntara que demonios le pasaba a aquella mujer mientras se limpia la herida.
- Si Samantha utilizo el cuchillo para defenderse (lo tenga o no actualmente) → Mientras se esta limpiando las manos se percata de una herida en su antebrazo que parece reciente. Eso la producira cierta confusión mientras s epregunta como y cuando se ha hecho aquella herida.
- Si Samantha ademas tiene el cuchillo y lo utilizo → Tambien observara la mancha de sangre que hay en el filo y lo limpiara con culpabilidad.
- Si no ocurre ninguno de los acontecimientos anteriores en el capitulo 2 → Simplemente sera un pasaje de reflexion donde Samantha trata de poner algunas ideas en lugar.

Una vez visitado este pasaje, debe quedar marcado par que no sea visitable de nuevo.

Cafeteria
En la cafeteria Samantha se la encuentra extrañamente llena de gente aunque no puede focalizar en el rostro de nadie. Una tipica cafeteria llena de mesas, y una barra de autoservicio. La gente se amontona en fila para coger una bandeja y recorrer la barra mientras va recofgiendo diferentes productos mientras se acercan a una cajera que espera para cobrar. Al echar la vista al fondo de la sala de alguna manera Samantha se percata en una mesa, donde se encuentra un joven chico con una sudadera negra que parece concentrado escribiendo o tal vez dibujando algo. El chico parece ser consciente de la mirada de Samantha, entonces alza la vista. Cuando su mirada se cruza con la del chico, Samantha nota sus mejillas sonrojarse y no puede evitar apartar la mirada. Cuando es consciente de ellos se averguenza aun mas, levantando de nuevo la mirada, pero la mesa esta ahora vacia.
Aqui Samantha puede tomar varios caminos, aparte de salir obviamente.
- Acercarse a la mesa → Samantha se acerca a la mesa, pero ya no hay ni rastro de aquel joven. Solo queda una hoja de papel que llama la atencion de Samantha.
	- Si Samantha coge la hoja → La hoja muestra un dibujo de una figura que Samantha reconoce de inmediato, una figura gotica, vestida con una camiseta sin mangas, un pantalon vaquero corto, unas medias de rayas y unos guantes que cubren sus antebrazos: Cheshire. Sin embargo, Samantha se percata de que el dibujo muestra a la joven adolescente con unos rasgos felinos. El dibujo se guardara en el inventario.
- Hacer cola para comprar → Samantha coge una bandeja y avanza por la barra mirando los diferentes productos que hay. Nada realmente apetecible, de alguna manera toda la comida tiene un aspecto pasado, algunos sandwiches incluso con algo de moho. El estomago le ruge momentaneamente y solo cuando alguien detras de ella le mete prisa decide coger uno al azar. Al llegar a la caja, la mujer le dice el precio. Samantha se queda paralizada, se toca los bolsillos del pantalon pero no tiene nada de dinero. Cuando la verguenza de la situación empieza a apoderarse de ella. Una voz a su espalda anuncia que él pagara. Samantha se gira, es el joven chico de la mesa que le sonrie mientras da un billete a la cajera para que se cobre. De nuevo Samantha puede notar como sus mejillas se sonrojan, pero una pregunta sale de sus labios “¿quien eres?”. La sonrisa del chico desaparece, dando lugar a un gesto mas triste, as “depresivo”, siin decir nada el chico se ajusta la capucha cubriendo su pelo y sus ojos y se aleja. Samantha se queda confundida, pero antes de que pueda reaccionar de nuevo la cajera y el resto de clientes vuelven a meterla prisa. Samantha agarra el sandwich guardandolo. El sandwich se guardara en el inventario.

Si Samantha vuelve a visitar este lugar por 2º vez en adelante, el texto inicial cambiara ya que en lugar de recorrer la habitacion como la primera vez, simplemente debe hacerse referencia a que la cafeteria parecia seguir ajena a nada mas, la gente se movia de un lado a otro entre mesas, comprando comida y consumiendola sin prestar atencion a nada mas.

Biblioteca
En la biblioteca Samantha se encuentra una habitacion de varios pasillos con alargadas mesas entre estanterias llenas de libros y un pequeño escritorio con una mujer que sirve como “recepcion”. El lugar esta en completo silencio. Samantha avanza mirando las enromes estanterias de libros, algo fascinada, siempre le gusto leer, le resultaba reconfortante. Entonces se tropieza con un pequeño carrito para dejar libros. El sonido es ensordecedor. Todo el mundo se gira hacia ella. La mujer de recepcion se levanta y avanza hacia ella mientras le dice que no se puede montar ruido y la exije que si no sabe estar en silencio se marche. Samantha se disculpa.
Desde aqui Samantha puede salir de la habitacion o Explorar los pasillos de libros.
- Si Samantha explora los pasillos de libros → Samantha se pierde entre los diferentes pasillos, recorriendo con la vista estanteria tras estanteria. ve algunos de sus favoritos “Alicia en el pais de las maravillas”, “los tres mosqueteros”, “el extraño caso del doctor jekyll y mister hyde”, “dracula” y un sin fin de ellos mas. Mientras esta absorta recorriendo las diferentes tomos, le parece escuchar un pequeño susurro a sus espaldas. Se gira lentamente y ve a una joven chica pelirroja, vestida con un vestido inmaculado precioso. La chica tiene un libro abierto y una hoja de papel, parece estar trabajando arduamente en algo. Se la nota frustrada se lleva una mano a su pelo lacio perfectamente cepillado. Entonces en un momento la chica se da cuenta de la mirada de Samantha sobre ella. Con el ceño fruncido levanta su mirada y la encara. “¿Tengo monos en la cara o algo?”. El tono es muy desagradable. Samantha aparta la mirada sin decir nada. La chica suelta un bufido, mientras cierra el libro de mala manera, se levanta y se marcha. Samantha no puede evitar observarla mientras se aleja, entonces ve como del libro se cae un pequeño trozo del papel. Samantha siente el impulso de avisarla de hecho comienza a decir “Oye!” pero un carraspeo la detiene. Se gira ve a la recepcionista mirandola de forma de reprimenda. Entonces Samantha se calla, se acerca al pequeño trozo de papel y lo recoge. El papel muestra un extraño texto:
“Un circulo estrecho triste y decaido por un puente caminaba.
Lo habían confundido con una letra y eso lo apenaba.
Al final del puente con el infinito se topo.
Parecia cansado y abatido, asi que a ponerse en pie lo ayudo.
Verse erguidos, uno junto al otro, a ambos animo.
Asi decidieron esperar, en aquel paraje otoñal, entre luces y campanas la llegada de la Navidad.”
Samantha quedara mas confundida y guardara el papel en el inventario.

Entrar a la biblioteca desde la 2º vez en adelante, solo deberia mostrar a Samantha entrar en la biblioteca y a la recepcionista mirandola de malas maneras.

Volver al hall
Salir desde cualquiera de las habitaciones que requiera un cambio de habitación para volver al hall. La primera vez que se vuelva al hall debe mostrar una descripción del doctor Hartman saliendo de la sala de consultas. Esto desbloquea una opción nueva 
- Ir a la sala de consultas.

Sala de consultas
Samantha hace un recorrido con la mirada de la sala de consultas que simplemente parece igual que cuando estuvo ella en el capitulo anterior. Aqui se pueden
- Revisar escritorio → Samantha se acerca al escritorio y puede ver varios expediente sobre la mesa, donde tres llaman su atencion. Uno menciona a una joven idilica que guarda un secreto que la atormenta. Otro habla de un deportista obsesionado con el rendimiento. Y el ultimo habla de un joven con conducta depresiva.
- Revisar el archivador → Samantha recorre con los dedos diferentes expedientes hasta que se paraliza cuando encuentra uno con su nombre.
 	- Si Samantha lee su expediente → Es un expediente de varias paginas donde se cuenta la historia de una Samantha de 8 años, que mostraba cierta conducta inexpresiva que preocupaba a sus padres y recurrieron llevara a un profesional. El doctor diagnostica una especie de “incapacidad para mostrar emociones o expresarlas”. Entonces una noche mientras su madre cocina se hace un pequeño corte, mostrando dolor y llendose al baño para coger una tirita, de alguna manera Sam coge el cuchillo y se hace ella misma un pequeño corte soltando un quejido de dolor y frunciendo el ceño. De alguna manera ser consciente de eso, hizo sonreir a la niña ya que en sus palabras “es como los demas”.
Si Samantha lee el expediente completo debe marcarse como hito, pues seria una porcion de la verdad que influira en el final a conseguir al final de la historia no solo del capitulo.
Si Samantha no lee el expediente completo, el avance de la “Verdad” no subiria.
Ademas si Samantha ha leido el expediente completo y utilizo el cuchillo en el capitulo anterior al revisarse los brazos tratando de descubrir si lo que dice ese expediente es real, vera una cicatriz en el brazo que la horroriza. Si no utilizo el cucho no descubrira ninguna cicatriz en este momento.
Ademas si el expediente s eha leido por completo, la enfermera Marta hara aparición descubriendo sus actos.

Dado que la aparición de Marta puede ocurrir en varios momentos hay una secuencia que se repetiria

Marta
Si Marta acorrala a Samantha hay varias cosas que pueden ocurrir
Samanta puede trata de huir esquivando → Esto solo funcionaria una vez. Es decir, utilizar esta opcion debe quedar marcada como utilziada si el jugador acaba encontrandose con Marta varias veces. Si intenta esquivar a Marta una segunda vez, entonces fallara la huida y Marta agarrara a Samantha y la encerrara en su habitacion 207.
Si samanta tiene el cuchillo puede tratar de defenderse con él. De forma similar esto solo funcionaria una vez. Es decir la primera vez que se intente defender el resultado sera exitoso, Samantha se defiende con el cuchillo hiriendo a Marta en el brazo y sale corriendo. Hacer esto hace que Samantha se percate de que en su brazo a aparecido una cicatriz. Para la segunda vez, Marta tiene el brazo vendado y si el jugador trata de usar de nuevo el cuchillo esta vez Marta lo esquiva agarra la muñeca de Samantha y la retuerce haciendo que esta suelte el cuchillo, quedando encerrada de nuevo en su habitacion 207 y el cuchillo debe desaparecer del inventario.
Que Marta atrape a Samantha y la encierre en la habitación 207 hara que baje un punto de cordura.

Escaleras
Si se llega hasta aqui justo cunado se ha visto a Cheshire haciendo señas, entonces al llegar a las escaleras habra un pequeño dialogo con Cheshire sobre el plan fallido en el capitulo 2.
Si venir a este pasaje sin que Cheshire este esperando, entonces Samantha hara la acción de subir las escaleras pero al oner un pie en el primer peldaño pueden ocurrir dos pequeñas narraciones diferentes
- Si Samantha se cruzo con la extraña mujer de la planta 3 → Samantha tiene el pequeño recuerdo de lo ocurrido y escalofrio le recorre la espalda
- Si Samantha no se cruzo con la extraña mujer de la planta 3 → Samantha simplemente siente una inquietud al ver la oscuridad de los pisos superiores.
Independientemente percibe algo moverse en la oscuridad lo que le hace sentirse mas inquieta. Entonces ve un destello azul y algo salta hacia ella asustandola. La autora del susto es Cheshire, que cuando ve a Samantha caer de espaldas se siente culpable y se acerca a ella pidiendo perdon.
Al final Cheshire revela un nuevo destino, el Patio, a traves de una puerta tras las escaleras. Si Samantha tiene en su inventario el acertijo encontrado en la biblioteca, puede preguntar a cheshire por él. Quien puede ojear el acertijo y dar una pequeña pista, ademas de un chiste que rompe la 4º pared.
Si cheshire asusta a Samantha la cordura bajara un punto.

Recepcion
Si Samantha decide meterse en la recepcion, la primera vez habra que describir todo el lugar y percatarse de que el destello que la cego en la puerta principal, viene de una llave que se encuentra en una vidriera cerrada con un candado de numeros. 
Si se inspeccionar el candado se puede ver que pide 4 numeros y deber habilitar un campo de texto para que el usuario rellene. Si el usuario mete el numero correcto (que sera 0812), la vidriera se abrira Samantha coge la llave y era que la etiqueta que tiene colgada pone “Puerta Principal”. Si el numero introducido no es correcto entonces simplemente Samantha soltara el candado frustrada.
Cuando Samantha elija salir de la recepcion, si tiene la llave se encontrara con Marta dando lugar a un encuentro con ella descrito antes. Sino tiene la llave, simplemente volvera al hall principal.

Habitación 207
Si Samantha acaba aqui encerrada de nuevo tras el encuentro con Marta, habra que hacer una introspeccion de ella mientras piensa como salir ahora que esta encerrada de nuevo. Entonces se abrira la puerta y por ella se asomara Cheshire. Dando lugar a un pequeño dialogo
- Si Cheshire ya desvelo la puerta del patio → Cheshire recriminara a Samantha que no la hace caso y se marcha por el patio
- Si Cheshire no revelo la puerta del patio → Entonces Cheshire se “burla” de Samantha en sus vagos intentos de escapar mientras le dice que ella tiene la forma de salir.
Sea cual sea el resultado del dialogo, esto llevara a la hall principal de la planta 1 donde el usuario puede seguir.

Patio
Si Samantha sale al patio, todas las demas opciones quedaran deshabiltiadas, es decir desde aqui no se puede volver a entrar. En el patio Samantha vera a diferentes personas, entre gente que luce vestida como pacientes de hospital y parecen caminar cabizbajos como seres sin alma que divagan por el lugar. Tambien otras personas vestidas con conjuntos de enfermeria acomañando o atendiendo pacientes. Tambien se fijara en un chico que parece correr alrededor del patio y en Cheshire escondida en unos arbustos que hace señas para que se acerque a ellas.
Antes de que Samantha pueda moverse, El chico deportista parece tropezarse y cae al suelo.
Samantha puede:
- Ir a ayudar al chico → Se acerca con precaución, el chico lucce agotado jadeando al limite del esfuerzo fisico y maldice que necesita mejorar su rendimiento. Si Samantha tiene en su inventario el sandwich puede ofrecerselo. Sino solo ayudarlo a levantarse.
	- Si Samantha le ofrece el sandwich al chico → Este observa durante un momento y luego la furia se apodera de él tirando el sandwich del chico a un lado y recriminando a Samantha si la esta ofreciendo drogas y que se cree, que él nunca ha aceptado esas sustancias. Unos enferemeros intervendran antes de que el chico pueda hacer nada mas y se llevaran al chico que se revuelve en sus brazos.
	- Si Samantha simplemente lo ayuda a levantarse → El chico le dara las gracias y seguira corriendo sin mas.
- Encontrarse con Cheshire → Si Samantha se acerco al chico antes, Cheshire le preguntara porque se molesta en ayudar a los demas, si el chico reacciono de forma violenta, ademas se burlara diciendo que eso es lo que la espera si ayuda a otros, que la traten de forma violenta.
Independientemente, Cheshire muestra al final un hueco entre los arbustos y puede verse una vaya rota por la que Samantha puede escaparse. Antes de salir Samantha da un vistazo atras. Si se cruzo con la extraña mujer de la planta 3, entonces vera como dede una de las ventanas de la tercera planta ve a una figura asomada en una ventana. El destello azul de los ojos es inconfundible. La mujer la mira fijamente. Samantha sale finalmente dando por finalizado el capitulo 3 y yendo hacia el pasaje epilogo.

Epilogo
Al igual que los capitulos anteriores se mostrara una pequeña escena. En esta ocasion se muestra una habitacion oscura en la que se escucha unos ruidos de algo rascando la pared. La oscuridad se esclarece y se puede ver a la extraña mujer de la planta 3 encorvada arañando incansable la pared. Entonces por un momento se detiene, gira su cabeza para mirar por encima del hombre, entonces sale corriendo a cuatro patas adentrandose en la oscuridad, dejando a la vista la pared. Los arañazos parecen formar una palabra. Esta palabra debe ser similar a la del capitulo 2, es decir una palabra que permita que al acceder al capitulo 4 permita saber que ha ocurrido anteriormente.

---

## Añadido del autor (2026-11-08): afinidad con Cheshire

> Texto literal del autor, entregado después del esquema. Quién lo resuelve: canon de la mecánica,
> diseno-narrativo (T-024); qué decisiones del cap. 3 la mueven, diseno-capitulos (T-002,
> `diseno/cap3/diseno.md` D-26); el valor que trae el cap. 2 y su paso entre capítulos, arquitectura (T-023).

Una cosa que es importante, que olvide mencionarlo en el esquema, y es que a partir de este capitulo hay que empezar a "jugar" con la afinidad con Cheshire, ya que sera clave de cara al final de la historia.

No se quien tendra que resolverlo, pero añadelo al esquema e indica quien tiene que hacerlo. Basicamente, dan afinidad con Cheshire todas aquellas decisiones que conlleven hacer caso a la joven gotica, mientras que llevarle la contraria, discutir con ella o no aceptar su ayuda bajarian la afinidad.-

Como ejemplos del capitulo 2:
Aceptar el cuchillo -> Subiria la afinidad.
Rechazarlo -> La bajaria.

Pedirle ayuda para distraer a marta la subiria. Pero arrepentrise tras el alboroto y entrar en la sala de consultas recriinandola que no deberia haber hecho eso, la bajaria
