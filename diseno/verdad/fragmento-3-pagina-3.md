---
id: verdad/3/pagina/3
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/3/pagina/3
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
Esqueleto de diseno-capitulos (T-214, 2026-12-24). Pasaje: «_frag/verdad/3/pagina/3», en shared/verdad/fragmento-3.twee (lo escribe implementacion).
De docs/VERDAD.md: el lector común (shared/logic/verdad.twee) pagina, decide «completo» (llegar a la hoja 3) y suma la Verdad: la hoja no lee ni escribe estado.
Canon: M-11, P-002 Parte 3, SAM-15, JUS-01, JUS-02, JUS-04, CHE-01, CHE-02; P2; N8 (bible/control-calidad.md). El dibujo es el de shared/comun/dibujo.twee (caps. 3 y 4).
Texto del autor, retoques aceptados (F3-3, F3-9 a F3-12) y notas de editor: diseno/verdad/_borrador-fragmento-3.md, «Hoja 3».
El marco (encontrar el diario y abrirlo) es del soporte de cada capítulo, no de esta hoja; el soporte no puede decir de quién es ni que hay un nombre detrás: se ve al cerrarlo, en la reacción (F3-13).
Siguiente paso: preparacion-pasaje («Narración», T-216). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
En la cafetería, la chica se sienta con Justin, descubre que la ha dibujado como un gato y se ríe.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es una página del **diario de Justin**: primera persona y en pasado (EST-01: documento). Contenedor `<div class="pagina-libro">`, como en los fragmentos 1 y 2.
- Está en la mesa más apartada de la cafetería del instituto: nadie se mete contigo si no saben que estás ahí. Dibuja, absorto.
- **El golpe de una bandeja contra la mesa** lo sobresalta (F3-12). Es ella: «¿Puedo sentarme aquí?». Está todo lleno: «¿te importa?». Él niega con la cabeza, es decir, la deja sentarse. Ella sonríe y se sienta.
- **Su aspecto, de cerca:** el pelo negro que acaba en puntas descoloridas, los guantes hasta los codos, la camiseta sin mangas con un gato que sonríe.
- No se dicen nada. Ella come y lo mira; él evita su mirada y sigue dibujando. «¿Puedo ver alguno de tus dibujos?»
- La tiene cerca: **ojos azules**, que el maquillaje oscuro hace más grandes. **«Eso era lo que le faltaba al dibujo»** (F3-11).
- Él se inclina para tapar la hoja; ella siente más curiosidad y se acerca hasta que sus brazos se tocan: «Por favor, déjame verlos». Él se aparta y la deja.
- Ella coge la hoja y frunce el ceño: ¿es ella?, ¿un gato?, con cola y orejas. «¿Así es como me ves?» No suena enfadada.
- Él, tartamudeando: es lo que transmitía aquella vez, cuando se enfrentó a los abusones. Su etiqueta es **`Yo:`**, nunca `Justin:` (F3-10).
- Ella lo mira unos segundos, parpadea, mira el dibujo y **se echa a reír**: «Así que por eso me mirabas tanto».
- La hoja termina ahí, **sin firma**: su nombre está en la parte de atrás del diario y se ve en la reacción (F3-13, JUS-02).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Los del texto del autor (borrador).

## Prohibido
- Decir o insinuar que la chica es Samantha, o llamarla «Samantha» o «Cheshire»: solo «ella», «la chica» y la etiqueta `Chica:` (P2, F3-2).
- El **llavero** (CHE-16) y el mechón rosa: aún no existen.
- Las cicatrices de ella y lo que tapan los guantes; cualquier pista de heridas o de la muerte de Justin (JUS-05, N8).
- La palabra «acoso» y las etiquetas clínicas (M-07): se cuenta lo que hacen.
- Su nombre, en cualquier parte de la hoja.
- Señalar que tampoco esta vez le da las gracias.
- Nada romántico más allá de la cercanía y la vergüenza: es una escena tierna entre adolescentes.
- Contradecir el dibujo que ya se vio (orejas, ojos rasgados, sonrisa ancha), o decir que es el mismo papel.
- Enlaces o macros de estado: la navegación es del lector y el cierre, del capítulo.

## Tono
Tímido y observador. Se fija en lo que dibujaría antes que en lo que siente, y no se compadece (voz: PROPUESTA del borrador). Tiene que sonar distinto de Hartmann. Vergüenza y ternura; ella, directa y risueña. Termina en luz.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna. Forma fija (M-11): el mismo texto en cualquier capítulo que muestre el fragmento 3.

## Narración
<!-- Texto del autor (2026-12-24, `diseno/verdad/_borrador-fragmento-3.md`), preparado en T-216 con los retoques F3-9 a F3-12, las notas de editor y la ortografía. Versión pulida aprobada por él (2026-12-25). Sin cabecera ni firma (autor; F3-13).
Etiquetas: `Chica:` en morado, el color de Cheshire, como antes de presentarse (bible/estilo.md); `Yo:` en el marrón de Justin oscurecido, `#8a5018`, porque `#c0803a` no se lee bien sobre el papel (como el ocre de Samantha).
Texto plano: la implementación lo traduce a Harlowe. -->
<div class="pagina-libro">
El día había sido normal. Estaba en la cafetería, en la mesa más apartada, como siempre. Nadie se mete contigo si no saben que estás ahí. Estaba totalmente inmerso en mi cuaderno cuando el golpe de una bandeja contra la mesa me sobresaltó.

(text-colour:purple)[Chica:] —¿Puedo sentarme aquí?

Alcé la vista y allí estaba. Era ella. El pelo negro le terminaba en unas puntas descoloridas sobre los hombros. Llevaba los mismos guantes hasta los codos y una camiseta sin mangas con un gato que sonreía.

(text-colour:purple)[Chica:] —Perdón… pero es que está todo lleno… ¿Te importa?

Miré alrededor. Estaba en lo cierto: la cafetería estaba a rebosar. Negué con la cabeza. Ella me sonrió mientras se sentaba. No nos dijimos nada. Se puso a comer, aunque pude notar que me miraba. Yo trataba de evitar su mirada y seguía con mi dibujo. Entonces, de nuevo, escuché su voz.

(text-colour:purple)[Chica:] —¿Puedo ver alguno de tus dibujos?

Estaba un poco más cerca, y me miraba con unos ojos azules que parecían más grandes debido al maquillaje oscuro. Eso era lo que le faltaba al dibujo. Me pudo el nerviosismo y me incliné sobre la hoja, pero aquello solo despertó más su curiosidad. Se acercó hasta que nuestros brazos se tocaron.

(text-colour:purple)[Chica:] —Por favor, déjame verlos.

Me aparté y la dejé. Ella cogió la hoja y la observó. Frunció el ceño por un momento.

(text-colour:purple)[Chica:] —¿Se supone que soy yo? Parezco… ¿un gato? ¡Incluso has dibujado una cola! ¡Y las orejas!

Quise disculparme, pero entonces vi su cara muy cerca de la mía.

(text-colour:purple)[Chica:] —¿Así es como me ves?

Su voz no parecía enfadada.

(text-colour:#8a5018)[Yo:] —Es… es lo que… lo que transmitías aquella vez… cuando te enfrentaste a aquellos abusones…

Me miró unos segundos. Parpadeó. Luego miró el dibujo. Y se echó a reír.

(text-colour:purple)[Chica:] —Así que por eso me mirabas tanto.
</div>

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<div class="pagina-libro">
El día había sido normal. Estaba en la cafetería, en la mesa más apartada, como siempre. Nadie se mete contigo si no saben que estás ahí. Estaba totalmente inmerso en mi cuaderno cuando el golpe de una bandeja contra la mesa me sobresaltó.

(text-colour:purple)[Chica:] —¿Puedo sentarme aquí?

Alcé la vista y allí estaba. Era ella. El pelo negro le terminaba en unas puntas descoloridas sobre los hombros. Llevaba los mismos guantes hasta los codos y una camiseta sin mangas con un gato que sonreía.

(text-colour:purple)[Chica:] —Perdón… pero es que está todo lleno… ¿Te importa?

Miré alrededor. Estaba en lo cierto: la cafetería estaba a rebosar, y el ruido de los cubiertos lo llenaba todo. Negué con la cabeza. Ella me sonrió mientras se sentaba. No nos dijimos nada. Se puso a comer, aunque pude notar que me miraba. Yo trataba de evitar su mirada y seguía con mi dibujo. Entonces, de nuevo, escuché su voz.

(text-colour:purple)[Chica:] —¿Puedo ver alguno de tus dibujos?

Estaba un poco más cerca, y me miraba con unos ojos azules que parecían más grandes debido al maquillaje oscuro. Eso era lo que le faltaba al dibujo. Me pudo el nerviosismo y me incliné sobre la hoja, pero aquello solo despertó más su curiosidad. Se acercó hasta que nuestros brazos se tocaron. El lápiz se me quedó quieto entre los dedos.

(text-colour:purple)[Chica:] —Por favor, déjame verlos.

Me aparté y la dejé. Ella cogió la hoja y la observó. Frunció el ceño por un momento.

(text-colour:purple)[Chica:] —¿Se supone que soy yo? Parezco… ¿un gato? ¡Incluso has dibujado una cola! ¡Y las orejas!

Quise disculparme, pero entonces vi su cara muy cerca de la mía.

(text-colour:purple)[Chica:] —¿Así es como me ves?

Su voz no parecía enfadada.

(text-colour:#8a5018)[Yo:] —Es… es lo que… lo que transmitías aquella vez… cuando te enfrentaste a aquellos abusones…

Me miró unos segundos. Parpadeó. Luego miró el dibujo. Y se echó a reír.

(text-colour:purple)[Chica:] —Así que por eso me mirabas tanto.
</div>

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «y el ruido de los cubiertos lo llenaba todo», en la cafetería (sonido).
- «El lápiz se me quedó quieto entre los dedos», cuando sus brazos se tocan (gesto; deja ver los nervios sin nombrarlos).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
