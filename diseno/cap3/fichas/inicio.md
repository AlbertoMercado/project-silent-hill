---
id: cap3/inicio
capitulo: 3
estado: implementada
pasaje: Inicio
aprobacion: 2026-12-13
tipo: hub
personajes: [samantha, marta, cheshire, hartmann]
lugares: [hospital]
lee_estado: [$estado's heredado's cap2's cheshire; $estado's cap3's cheshire_hall]
escribe_estado: [$estado's cap3 e $estado's inventario (guarda de primera vez, con _frag/cap3/estado_inicial)]
salidas: [cap3/estado-inicial, cap3/hall/menu]
longitud: larga
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Inicio». Decisiones: D-06, D-07, D-19, D-28, D-45 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha, recién salida de la sesión con Hartmann, está en el hall; Marta la increpa y se va, y Samantha tiene que decidir adónde ir.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha está en mitad del hall principal tras la sesión con Hartmann del final del cap. 2 (esquema).
- Marta la increpa: que se vaya a su habitación y deje de molestar (esquema; trato de MAR-02).
- Después Marta se aleja por uno de los pasillos y desaparece; no se dice adónde ni por qué (D-28). La recepción queda desatendida.
- En el hall está la estatua de mármol que se parece a Hartmann (D-19, HAR-05).
- Al final, el menú del hall (`_frag/cap3/hall/menu`).
- Con guarda de primera vez, muestra `_frag/cap3/estado_inicial` antes de nada (D-45).
- Tras irse Marta, Samantha no vuelve a sentarse: ya está de pie y da el primer paso (decidido por el autor, T-060). El repaso del hall nombra la recepción, aunque aún no esté en el menú (D-37).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Base: «Inicio» del `.twee` (Marta, la estatua, la marcha de Marta).
- HOS-05: fluorescentes que parpadean, baldosas, olor a desinfectante.

## Prohibido
- Adelantar SAM-07, HAR-07 o MAR-06: solo los cuenta el fragmento 1 (V-5, M-11)
- Que Marta mire o mencione la recepción o la vitrina.
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Tensión contenida; Samantha aún aturdida por la sesión.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `$estado's cap3's cheshire_hall` es esperando: un párrafo más antes del menú, en el que Samantha mira a la escalera y ve a Cheshire escondida detrás, sonriendo y haciéndole señas cómplices para que se acerque (esquema; base: «Cheshire Hall» del `.twee`). Ese día el destino de la escalera es acercarse a Cheshire (D-35).

## Narración
<!-- Texto del autor (T-060): base del .twee en presente (EST-01), con las correcciones aceptadas. La guarda y los (display:) los fija implementacion (D-45, D-35). -->
(if: visits is 1)[(display: "_frag/cap3/estado_inicial")]
<span class="titulo">CAPÍTULO 3 - LA HUIDA</span>

El eco de sus pasos resuena en el vasto hall principal del hospital. Samantha camina despacio, con la cabeza gacha, los hombros pesados como si cada movimiento le costara un mundo. El suelo de baldosas refleja la luz grisácea que entra por los altos ventanales, aunque nada en aquel lugar transmite calor ni vida.
En el centro del vestíbulo, se detiene frente a una estatua de mármol. Representa a un hombre erguido, con gesto solemne, sosteniendo un libro contra el pecho.
Samantha lo observa fijamente, frunciendo el ceño.
La escultura, con sus rasgos finos y el porte distinguido, le resulta inquietantemente familiar.

(text-colour:yellow)[Samantha:] —¿Hartmann…? No… no puede ser… ¿o sí? —murmura.

Insegura, sacude la cabeza. El cansancio la vence: se sienta en el suelo, apoyando la espalda contra el pedestal frío de la estatua. Abraza sus rodillas y trata de poner en orden sus pensamientos.
Si de verdad está en un hospital psiquiátrico… ¿cómo ha llegado hasta allí? ¿Desde cuándo lleva en ese lugar?
Y lo más importante… ¿por qué alguien como ella va a estar en un sitio así?
La última pregunta retumba en su mente como un golpe, y un dolor punzante la atraviesa de inmediato. Samantha se lleva ambas manos a la cabeza, apretando los ojos con fuerza para soportar la migraña. Su respiración se acelera, hasta que una voz áspera la arranca de su ensimismamiento.

(text-colour:red)[Enfermera Marta:] —¿Qué haces ahí tirada?

Samantha abre los ojos y alza la mirada con cautela. Frente a ella, la figura rígida de la enfermera Marta la contempla con gesto de desaprobación, los labios apretados en una línea severa. Su uniforme blanco está perfectamente planchado, pero sus ojos transmiten una impaciencia gélida.
Samantha, incómoda, se incorpora lentamente ayudándose de la estatua como apoyo. No se atreve a responder.

(text-colour:red)[Enfermera Marta:] —¿Ya terminaste la sesión con el doctor? —dice, echando un vistazo fugaz a la Sala de Consultas de la que Samantha ha salido hace apenas unos minutos.

Samantha asiente tímidamente, sin pronunciar palabra.

(text-colour:red)[Enfermera Marta:] —Entonces vuelve a tu habitación y deja de estorbar de una vez.

Su tono es cortante, casi cruel. Sin darle más importancia, Marta se gira y camina con paso firme hacia uno de los pasillos, desapareciendo tras una esquina.
Samantha se queda en silencio, observando cómo se aleja. Cuando vuelve la vista al vestíbulo, repara en los carteles de las grandes puertas dobles:
//"Cafetería"//, al fondo a la izquierda. //"Biblioteca"//, al otro lado del hall.
Cerca, una pequeña puerta marcada con el símbolo de los Aseos.
Además, distingue la Recepción, donde la enfermera Marta suele vigilar, la puerta principal cerrada al exterior y, en el centro, la amplia escalera que conecta con los pisos superiores.
Por primera vez desde que despertó, Samantha percibe el hospital en toda su extensión. Y con ello, el peso de una certeza la oprime:

(text-colour:yellow)[Samantha:] —Ahora solo tengo que encontrar una manera de salir de aquí… Me niego a creer que deba estar aquí —susurra.

Respira hondo y da el primer paso.
(if: $estado's cap3's cheshire_hall is "esperando")[
Samantha echa un vistazo a su alrededor preguntándose por dónde ir, y entonces… algo llama su atención.
Entre las sombras, detrás de la escalera, percibe una figura menuda que la observa en silencio. Samantha entrecierra los ojos, su corazón acelerado.
Un destello de azul, una sonrisa ladeada, unas medias de rayas moradas y negras.
Cheshire.
La chica gótica la saluda con la mano, divertida, como si el caos de hace un rato nunca hubiera ocurrido. Luego, llevándose un dedo a los labios en gesto de complicidad, le hace señas para que se acerque.
]

(display: "_frag/cap3/hall/menu")

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
(if: visits is 1)[(display: "_frag/cap3/estado_inicial")]
<span class="titulo">CAPÍTULO 3 - LA HUIDA</span>

El eco de sus pasos resuena en el vasto hall principal del hospital. El aire huele a desinfectante. Samantha camina despacio, con la cabeza gacha, los hombros pesados como si cada movimiento le costara un mundo. El suelo de baldosas refleja la luz grisácea que entra por los altos ventanales, aunque nada en aquel lugar transmite calor ni vida. Sobre su cabeza, un fluorescente zumba y parpadea.
En el centro del vestíbulo, se detiene frente a una estatua de mármol. Representa a un hombre erguido, con gesto solemne, sosteniendo un libro contra el pecho. El mármol pulido brilla sin una mota de polvo.
Samantha lo observa fijamente, frunciendo el ceño.
La escultura, con sus rasgos finos y el porte distinguido, le resulta inquietantemente familiar.

(text-colour:yellow)[Samantha:] —¿Hartmann…? No… no puede ser… ¿o sí? —murmura.

Insegura, sacude la cabeza. El cansancio la vence: se sienta en el suelo, apoyando la espalda contra el pedestal frío de la estatua. Nota la piedra a través de la ropa, dura y helada. Abraza sus rodillas y trata de poner en orden sus pensamientos.
Si de verdad está en un hospital psiquiátrico… ¿cómo ha llegado hasta allí? ¿Desde cuándo lleva en ese lugar?
Y lo más importante… ¿por qué alguien como ella va a estar en un sitio así?
La última pregunta retumba en su mente como un golpe, y un dolor punzante la atraviesa de inmediato. Samantha se lleva ambas manos a la cabeza, apretando los ojos con fuerza para soportar la migraña. Su respiración se acelera, ruidosa en el silencio del vestíbulo, hasta que una voz áspera la arranca de su ensimismamiento.

(text-colour:red)[Enfermera Marta:] —¿Qué haces ahí tirada?

Samantha abre los ojos y alza la mirada con cautela. Frente a ella, la figura rígida de la enfermera Marta la contempla con gesto de desaprobación, los labios apretados en una línea severa. Su uniforme blanco está perfectamente planchado, pero sus ojos transmiten una impaciencia gélida.
Samantha, incómoda, se incorpora lentamente ayudándose de la estatua como apoyo. No se atreve a responder.

(text-colour:red)[Enfermera Marta:] —¿Ya terminaste la sesión con el doctor? —dice, echando un vistazo fugaz a la sala de consultas de la que Samantha ha salido hace apenas unos minutos.

Samantha asiente tímidamente, sin pronunciar palabra.

(text-colour:red)[Enfermera Marta:] —Entonces vuelve a tu habitación y deja de estorbar de una vez.

Su tono es cortante, casi cruel. Sin darle más importancia, Marta se gira y camina con paso firme hacia uno de los pasillos, desapareciendo tras una esquina. El golpeteo de sus zapatos sobre las baldosas tarda un poco más en apagarse.
Samantha se queda en silencio, observando cómo se aleja. Cuando vuelve la vista al vestíbulo, repara en los carteles de las grandes puertas dobles:
//“Cafetería”//, al fondo a la izquierda. //“Biblioteca”//, al otro lado del hall.
Cerca, una pequeña puerta marcada con el símbolo de los aseos.
Además, distingue la recepción, donde la enfermera Marta suele vigilar, la puerta principal cerrada al exterior y, en el centro, la amplia escalera que conecta con los pisos superiores.
Por primera vez desde que despertó, Samantha percibe el hospital en toda su extensión. Y con ello, el peso de una certeza la oprime:

(text-colour:yellow)[Samantha:] —Ahora solo tengo que encontrar una manera de salir de aquí… Me niego a creer que deba estar aquí —susurra.

Respira hondo y da el primer paso.
(if: $estado's cap3's cheshire_hall is "esperando")[
Samantha echa un vistazo a su alrededor preguntándose por dónde ir, y entonces… algo llama su atención.
Entre las sombras, detrás de la escalera, donde la luz de los fluorescentes apenas llega, percibe una figura menuda que la observa en silencio. Samantha entrecierra los ojos, su corazón acelerado.
Un destello de azul, una sonrisa ladeada, unas medias de rayas moradas y negras.
Cheshire.
La chica gótica la saluda con la mano, divertida, como si el caos de hace un rato nunca hubiera ocurrido. Luego, llevándose un dedo a los labios en gesto de complicidad, le hace señas para que se acerque.
]

(display: "_frag/cap3/hall/menu")

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «El aire huele a desinfectante» (olor; HOS-05).
- «Sobre su cabeza, un fluorescente zumba y parpadea» (sonido y luz; HOS-05).
- «El mármol pulido brilla sin una mota de polvo» (luz de la estatua; no cambia lo que representa).
- «Nota la piedra a través de la ropa, dura y helada» (tacto y temperatura; sin nombrar qué ropa lleva).
- «ruidosa en el silencio del vestíbulo» (sonido de su respiración).
- «El golpeteo de sus zapatos sobre las baldosas tarda un poco más en apagarse» (sonido; no dice adónde va Marta, D-28).
- Variante de Cheshire: «donde la luz de los fluorescentes apenas llega» (luz; HOS-05).

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
- Comillas rectas en los rótulos (`//"Cafetería"//`, `//"Biblioteca"//`; AVISO de `revisar_texto.py`). Opciones: a) dejarlas; b) comillas tipográficas, `//“Cafetería”//`; c) solo la cursiva. **Resuelta por el autor (2026-12-10): b**, aplicada en la narración enriquecida.
- Mayúsculas en la narración («la Sala de Consultas», «la Recepción», «los Aseos»; `destinos` y las demás fichas van en minúscula). Opciones: a) dejarlo así; b) minúscula («la sala de consultas», «la recepción», «los aseos»); c) mayúscula solo en los rótulos en cursiva. **Resuelta por el autor (2026-12-10): b**, aplicada en la narración enriquecida.
