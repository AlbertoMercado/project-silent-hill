---
id: cap4/campo-cheshire
capitulo: 4
estado: implementada
pasaje: Campo Cheshire
aprobacion: 2026-12-21
tipo: escena
personajes: [samantha, cheshire]
lugares: [exterior]
lee_estado: [inventario (Dibujo), c4's discusion, c4's dibujo (de dónde salió), reg (expedientes_cap3), $estado's verdad]
escribe_estado: [en los enlaces: c4 (discusion, dibujo, cheshire), inventario, afinidad −10, +10 o −20]
salidas: [Campo Dibujo Dado, Campo Dibujo Negado, Fuera de Blackwood, Valla Rota, Mirador, Lago, Ataque]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-168, 2026-12-17). Pasaje: «Campo Cheshire». Decisiones: D4-12, D4-28 (diseno/cap4/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D4-29 (c4 = $estado's cap4). Lugar: exterior (bible/lugares/exterior.md, T-178).
Siguiente paso: preparacion-pasaje («Narración», con texto del autor). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Samantha se acerca a Cheshire: sin el dibujo discuten; con el dibujo, Cheshire lo exige.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- **Sin el dibujo:** pequeña discusión; Samantha le dice que no pierda el tiempo. Afinidad **−10** y `discusion` si, en el enlace que lleva aquí o con guarda. Termina con los caminos del campo; Cheshire sigue buscando.
- **Con el dibujo:** Cheshire lo ve sobresalir del bolsillo y prácticamente exige que se lo dé. Dos enlaces: «Darle el dibujo» (+10, sale del inventario, `dibujo` dado, `cheshire` acompana) → `Campo Dibujo Dado`; «Negarse» (−20, `dibujo` negado, `cheshire` se_fue) → `Campo Dibujo Negado`.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Anochecer, niebla sobre el agua, frío, humedad, hierba, el hospital a la espalda y las luces de la mansión en lo alto (borrador, «El exterior es una isla»).

## Prohibido
- Que Cheshire diga por qué lo quiere.
- Que la discusión se repita (D4-12).

## Tono
Tensión; Cheshire desesperada con el dibujo, irascible sin él.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Sin el dibujo (la discusión, una vez); con el dibujo sin haber discutido (respuesta según dónde lo encontró: cap. 3 o valla); con el dibujo tras discutir (siempre lo encontró en la valla). El reproche de la discusión, según el cap. 3: si leyó los expedientes del escritorio (`expedientes_cap3` leidos) o el expediente completo (`$estado's verdad` ≥ 1), «escritorios y archivadores»; si no, «husmeando por todo el hospital» (autor, 2026-12-18). Las visitas al campo después de la discusión, sin el dibujo, no llegan aquí (D4-12): su texto está en `campo-abierto.md`.

## Narración
<!-- Texto del autor (2026-12-18), pulido con él en preparacion-pasaje: ortografía y formato de diálogo. La IA propuso, y el autor aceptó, la versión genérica del reproche («husmeando por todo el hospital») para quien no leyó expedientes. «Puede que incluso nos estén buscando»: lectura confirmada por el autor. Samantha lleva vaqueros (cap. 2, `planta3.twee`): el dibujo asoma del bolsillo del pantalón. «Cafetería»: cap. 3, `Cafetería Mesa`.
Los casos 2 y 3 comparten el final («Cheshire se queda pensativa…», «Dámelo» y la mirada de Cheshire, texto del autor del 2026-12-20, antes de los enlaces; lo leen «Campo Dibujo Dado» y «Campo Dibujo Negado»): implementacion lo hace fragmento común en vez de copiarlo (regla 7); el arranque de los casos 1 y 2 también es común.
Los enlaces («Darle el dibujo», «Negarse») y, sin el dibujo, los caminos del campo no van en el texto.
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Arranque común de los casos 1 y 2 (no ha discutido)**
Samantha se acerca a Cheshire, que sigue mirando de aquí para allá. Por primera vez, al menos desde que Samantha recuerda, no le presta atención.

(text-colour:yellow)[Samantha:] —¿Ocurre algo?
(text-colour:purple)[Cheshire: ] —No está… —dice, con una desesperación casi palpable en la voz—. No está por ningún lado… No puedo haberlo perdido, eso no…
(text-colour:yellow)[Samantha:] —¿Qué buscas? ¿Qué es tan importante?

**Caso 1. Sin el dibujo: la discusión**
Cheshire se gira por primera vez hacia ella y la mira un momento, casi como si le reprochara algo. Luego la ignora y vuelve a lo suyo.

(text-colour:purple)[Cheshire: ] —Tiene que estar en algún lado…

Samantha se atreve a acercarse y le pone una mano en el hombro mientras Cheshire, agachada de nuevo, revisa el suelo.

(text-colour:yellow)[Samantha:] —Se hace tarde. Puede que incluso nos estén buscando. No podemos perder el tiempo. ¿No podemos buscarlo en otro momento?

Aquello parece molestar a Cheshire. Se revuelve, le aparta la mano del hombro y la mira por encima de él, con el gesto serio.
**Si leyó expedientes en el cap. 3:**

(text-colour:purple)[Cheshire: ] —¿Tú puedes ir de un lado a otro registrando escritorios y archivadores, pero si yo me detengo un momento es perder el tiempo? —le reprocha.

**Si no:**

(text-colour:purple)[Cheshire: ] —¿Tú puedes ir de un lado a otro husmeando por todo el hospital, pero si yo me detengo un momento es perder el tiempo? —le reprocha.

**Sigue:**

(text-colour:yellow)[Samantha:] —No tienes que ponerte así. Solo digo que cuanto más tarde se haga, menos se verá, y más difícil será encontrar lo que sea que hayas perdido…
(text-colour:purple)[Cheshire: ] —¡Pues márchate! Nadie te detiene, ¿verdad? —responde, más enfadada—. Yo tengo que encontrarlo… Tiene que estar. Yo nunca lo perdería…

Samantha tiene que contenerse para no seguir discutiendo. Suelta un resoplido de frustración y se aleja de ella.
**Caso 2. Con el dibujo, sin haber discutido**
Cheshire se gira por primera vez hacia ella, y entonces ve una esquina blanca que asoma del bolsillo del pantalón de Samantha. Se le ilumina la cara y señala el bolsillo.

(text-colour:purple)[Cheshire: ] —¡Lo tienes tú! —repite, señalándolo sin parar.

Samantha se mira el bolsillo, saca la hoja que había doblado con cuidado y la despliega. Cheshire se acerca a mirarla, y el color le vuelve a la cara; la ansiedad de antes se desvanece.

(text-colour:purple)[Cheshire: ] —¡Sí! ¡Lo tienes tú! —salta de un lado a otro—. ¿Por qué lo tienes tú?

**Si lo cogió en el cap. 3:**

(text-colour:yellow)[Samantha:] —Lo encontré en la cafetería del hospital, sobre una mesa…

**Si lo encontró en la valla:**

(text-colour:yellow)[Samantha:] —Lo encontré tirado cerca de una valla rota…

**Sigue: final común**
Cheshire se queda pensativa unos segundos. Luego sacude la cabeza, como si apartara pensamientos que ahora no quiere afrontar, y se planta delante de Samantha con las manos extendidas.

(text-colour:purple)[Cheshire: ] —Dámelo, por favor… —Empieza en tono firme, pero acaba sonando casi como una súplica.

Samantha observa por un momento a Cheshire, que sigue frente a ella con los brazos extendidos. Sus ojos azules se clavan en ella pero, al contrario que otras veces, no hay en ellos esa mirada inquisitiva, como si quisiera leerla por dentro. Parece más bien un gatito con los ojos muy abiertos, tratando de despertar compasión.
**Caso 3. Con el dibujo, después de haber discutido**
Samantha vuelve a acercarse a Cheshire, que sigue buscando como una obsesa por cada rincón mientras murmura lo mismo una y otra vez.

(text-colour:yellow)[Samantha:] —¿Buscabas esto?

Cheshire se gira. Al principio su cara aún muestra parte del enfado de la discusión. Luego se fija en la hoja que le enseña Samantha y la alegría le vuelve de golpe. Se levanta tan deprisa que casi tropieza.

(text-colour:purple)[Cheshire: ] —¡Lo tienes tú! —dice, saltando a su alrededor—. ¿Por qué lo tienes tú?
(text-colour:yellow)[Samantha:] —Lo encontré tirado cerca de la valla.

**Sigue: el final común del caso 2** («Cheshire se queda pensativa…», «Dámelo, por favor…» y la mirada de Cheshire).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Arranque común de los casos 1 y 2 (no ha discutido)**
Samantha se acerca a Cheshire, que sigue mirando de aquí para allá. Por primera vez, al menos desde que Samantha recuerda, no le presta atención.

(text-colour:yellow)[Samantha:] —¿Ocurre algo?
(text-colour:purple)[Cheshire: ] —No está… —dice, con una desesperación casi palpable en la voz—. No está por ningún lado… No puedo haberlo perdido, eso no…
(text-colour:yellow)[Samantha:] —¿Qué buscas? ¿Qué es tan importante?

**Caso 1. Sin el dibujo: la discusión**
Cheshire se gira por primera vez hacia ella y la mira un momento, casi como si le reprochara algo. Luego la ignora y vuelve a lo suyo.

(text-colour:purple)[Cheshire: ] —Tiene que estar en algún lado…

Samantha se atreve a acercarse y le pone una mano en el hombro mientras Cheshire, agachada de nuevo, revisa el suelo. El hombro, desnudo y frío, está tenso como un cable.

(text-colour:yellow)[Samantha:] —Se hace tarde. Puede que incluso nos estén buscando. No podemos perder el tiempo. ¿No podemos buscarlo en otro momento?

Aquello parece molestar a Cheshire. Se revuelve, le aparta la mano del hombro y la mira por encima de él, con el gesto serio.
**Si leyó expedientes en el cap. 3:**

(text-colour:purple)[Cheshire: ] —¿Tú puedes ir de un lado a otro registrando escritorios y archivadores, pero si yo me detengo un momento es perder el tiempo? —le reprocha.

**Si no:**

(text-colour:purple)[Cheshire: ] —¿Tú puedes ir de un lado a otro husmeando por todo el hospital, pero si yo me detengo un momento es perder el tiempo? —le reprocha.

**Sigue:**

(text-colour:yellow)[Samantha:] —No tienes que ponerte así. Solo digo que cuanto más tarde se haga, menos se verá, y más difícil será encontrar lo que sea que hayas perdido…
(text-colour:purple)[Cheshire: ] —¡Pues márchate! Nadie te detiene, ¿verdad? —responde, más enfadada—. Yo tengo que encontrarlo… Tiene que estar. Yo nunca lo perdería…

Samantha tiene que contenerse para no seguir discutiendo. Suelta un resoplido de frustración y se aleja de ella. A su espalda, oye cómo Cheshire vuelve a remover las piedras.
**Caso 2. Con el dibujo, sin haber discutido**
Cheshire se gira por primera vez hacia ella, y entonces ve una esquina blanca que asoma del bolsillo del pantalón de Samantha. Se le ilumina la cara y señala el bolsillo.

(text-colour:purple)[Cheshire: ] —¡Lo tienes tú! —repite, señalándolo sin parar.

Samantha se mira el bolsillo, saca la hoja que había doblado con cuidado y la despliega. Cheshire se acerca a mirarla, y el color le vuelve a la cara; la ansiedad de antes se desvanece.

(text-colour:purple)[Cheshire: ] —¡Sí! ¡Lo tienes tú! —salta de un lado a otro—. ¿Por qué lo tienes tú?

**Si lo cogió en el cap. 3:**

(text-colour:yellow)[Samantha:] —Lo encontré en la cafetería del hospital, sobre una mesa…

**Si lo encontró en la valla:**

(text-colour:yellow)[Samantha:] —Lo encontré tirado cerca de una valla rota…

**Sigue: final común**
Cheshire se queda pensativa unos segundos. Luego sacude la cabeza, como si apartara pensamientos que ahora no quiere afrontar, y se planta delante de Samantha con las manos extendidas.

(text-colour:purple)[Cheshire: ] —Dámelo, por favor… —Empieza en tono firme, pero acaba sonando casi como una súplica.

Samantha observa por un momento a Cheshire, que sigue frente a ella con los brazos extendidos. Sus ojos azules se clavan en ella pero, al contrario que otras veces, no hay en ellos esa mirada inquisitiva, como si quisiera leerla por dentro. Parece más bien un gatito con los ojos muy abiertos, tratando de despertar compasión.
**Caso 3. Con el dibujo, después de haber discutido**
Samantha vuelve a acercarse a Cheshire, que sigue buscando como una obsesa por cada rincón mientras murmura lo mismo una y otra vez.

(text-colour:yellow)[Samantha:] —¿Buscabas esto?

Cheshire se gira. Al principio su cara aún muestra parte del enfado de la discusión. Luego se fija en la hoja que le enseña Samantha y la alegría le vuelve de golpe. Se levanta tan deprisa que casi tropieza; tiene las rodillas manchadas de tierra.

(text-colour:purple)[Cheshire: ] —¡Lo tienes tú! —dice, saltando a su alrededor—. ¿Por qué lo tienes tú?
(text-colour:yellow)[Samantha:] —Lo encontré tirado cerca de la valla.

**Sigue: el final común del caso 2** («Cheshire se queda pensativa…», «Dámelo, por favor…» y la mirada de Cheshire).
**Enlaces (casos 2 y 3)**
- «Darle el dibujo»: lleva a `Campo Dibujo Dado`.
- «Negarse»: lleva a `Campo Dibujo Negado`.
**Al final (caso 1)**
`_frag/cap4/caminos` con la tabla del campo.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «El hombro, desnudo y frío, está tenso como un cable» (tacto, temperatura; camiseta sin mangas, CHE-02).
- «A su espalda, oye cómo Cheshire vuelve a remover las piedras» (sonido; las piedras de `Campo Abierto`).
- «tiene las rodillas manchadas de tierra», en el caso 3 (vista; lleva rato rebuscando en el suelo).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
