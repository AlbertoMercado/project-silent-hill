---
id: cap3/patio/cheshire
capitulo: 3
estado: implementada
pasaje: Patio Cheshire
aprobacion: 2026-12-13
tipo: escena
personajes: [samantha, cheshire]
lugares: [hospital]
lee_estado: [$estado's cap3's deportista]
escribe_estado: []
salidas: [cap3/salida-patio]
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-002, 2026-11-27). Pasaje: «Patio Cheshire». Decisiones: D-26, D-43; HOS-04 (diseno/cap3/diseno.md).
Lo que sale de una variable de estado se nombra con su clave de D-34. Siguiente paso: preparacion-pasaje («Narración»).
Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Cheshire, en los arbustos, le muestra a Samantha una valla rota por la que escapar.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Samantha llega junto a Cheshire, escondida en los arbustos (esquema).
- Al final, Cheshire le muestra un hueco entre los arbustos con un tramo de valla rota por el que puede escapar (esquema, HOS-04).
- El enlace es salir por la valla (`Salida Patio`).

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- CHE-06.

## Prohibido
- Mostrar o insinuar un marcador de afinidad: es oculta (D-27, M-08); solo se nota en el trato de Cheshire (CHE-11)

## Tono
Complicidad, con crueldad si hubo deportista.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `deportista` levantado o sandwich: Cheshire le pregunta por qué se molesta en ayudar a los demás (esquema).
- `deportista` sandwich (reaccionó con violencia): además se burla: eso es lo que la espera si ayuda a otros, que la traten con violencia (esquema).
- `deportista` sin_ayudar: va directa a la valla.

## Narración
<!-- Borrador desde el esquema (T-060): el .twee no tiene texto. HOS-04 (valla rota tras los arbustos), CHE-06. «Te dije que había un modo de salir» remite a `_frag/cap3/escalera/patio`, que siempre se ve antes del patio (D-08). Qué hace Cheshire al final se deja a `salida-patio` (opción a de la DUDA). Aprobado por el autor tal cual (2026-12-09).
Texto plano por casos: la implementación lo traduce a Harlowe. -->
**Caso 1. Directa (`deportista` es sin_ayudar)**
Samantha aparta la mirada del chico caído. Algo le tira por dentro, pero se obliga a seguir. Cruza el patio entre los pacientes, que no se apartan ni la miran, y se agacha junto a los arbustos.

(text-colour:purple)[Cheshire: ] —Chica lista —susurra Cheshire, con una sonrisa de oreja a oreja—. Ya pensaba que no venías.

**Caso 2. Lo ayudó a levantarse (`deportista` es levantado)**
Samantha cruza el patio hasta los arbustos. A su espalda, los pasos del chico vuelven a marcar su ritmo sobre el cemento, vuelta tras vuelta.
Cheshire la espera agazapada entre las ramas, con los brazos cruzados y una ceja alzada.

(text-colour:purple)[Cheshire: ] —¿Se puede saber por qué haces eso?
(text-colour:yellow)[Samantha:] —¿El qué?
(text-colour:purple)[Cheshire: ] —Eso. —Señala con la barbilla hacia el chico—. Ayudar a los demás. ¿Por qué te molestas? Nadie aquí va a hacer lo mismo por ti.

Samantha no sabe qué contestar.
**Caso 3. Le ofreció el sándwich (`deportista` es sandwich)**
Samantha cruza el patio hasta los arbustos, todavía con el corazón desbocado. Los gritos del chico se han apagado tras alguna puerta, y los pacientes siguen caminando en círculos como si nada hubiera pasado.
Cheshire la espera agazapada entre las ramas, con los brazos cruzados y una ceja alzada.

(text-colour:purple)[Cheshire: ] —¿Se puede saber por qué haces eso?
(text-colour:yellow)[Samantha:] —¿El qué?
(text-colour:purple)[Cheshire: ] —Ayudar a los demás. ¿Por qué te molestas? —Chasquea la lengua—. Y mira cómo te lo agradecen: le ofreces comida y casi te arranca la cabeza. —Se inclina hacia ella, con una sonrisa torcida—. Acostúmbrate. Eso es lo que te espera cada vez que ayudes a alguien: que te traten así.

Samantha abre la boca para responder, pero no le sale nada.
**Texto común (los tres casos)**
Cheshire se da la vuelta y aparta unas ramas con ambas manos.

(text-colour:purple)[Cheshire: ] —Bueno, basta de charla. Mira.

Detrás de los arbustos, el muro alto da paso a un tramo de valla metálica. Los alambres están retorcidos y rotos, y entre ellos se abre un hueco lo bastante grande para que pase una persona agachada.

(text-colour:purple)[Cheshire: ] —Tu salida, señorita —canturrea Cheshire, con una reverencia exagerada—. ¿Ves? Te dije que había un modo de salir.

Samantha mira el hueco. El corazón le late con fuerza. Después de todo, la salida estaba aquí, escondida entre unos arbustos.
**Enlace**
- «Salir por la valla»: va a `Salida Patio` (la afinidad +10 de la salida va en el enlace al epílogo, en `Salida Patio`).

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Caso 1. Directa (`deportista` es sin_ayudar)**
Samantha aparta la mirada del chico caído. Algo le tira por dentro, pero se obliga a seguir. Cruza el patio entre los pacientes, que no se apartan ni la miran, y se agacha junto a los arbustos.

(text-colour:purple)[Cheshire: ] —Chica lista —susurra Cheshire, con una sonrisa de oreja a oreja—. Ya pensaba que no venías.

**Caso 2. Lo ayudó a levantarse (`deportista` es levantado)**
Samantha cruza el patio hasta los arbustos. A su espalda, los pasos del chico vuelven a marcar su ritmo sobre el cemento, vuelta tras vuelta.
Cheshire la espera agazapada entre las ramas, con los brazos cruzados y una ceja alzada.

(text-colour:purple)[Cheshire: ] —¿Se puede saber por qué haces eso?
(text-colour:yellow)[Samantha:] —¿El qué?
(text-colour:purple)[Cheshire: ] —Eso. —Señala con la barbilla hacia el chico—. Ayudar a los demás. ¿Por qué te molestas? Nadie aquí va a hacer lo mismo por ti.

Samantha no sabe qué contestar.
**Caso 3. Le ofreció el sándwich (`deportista` es sandwich)**
Samantha cruza el patio hasta los arbustos, todavía con el corazón desbocado. Los gritos del chico se han apagado tras alguna puerta, y los pacientes siguen caminando en círculos como si nada hubiera pasado.
Cheshire la espera agazapada entre las ramas, con los brazos cruzados y una ceja alzada.

(text-colour:purple)[Cheshire: ] —¿Se puede saber por qué haces eso?
(text-colour:yellow)[Samantha:] —¿El qué?
(text-colour:purple)[Cheshire: ] —Ayudar a los demás. ¿Por qué te molestas? —Chasquea la lengua—. Y mira cómo te lo agradecen: le ofreces comida y casi te arranca la cabeza. —Se inclina hacia ella, con una sonrisa torcida—. Acostúmbrate. Eso es lo que te espera cada vez que ayudes a alguien: que te traten así.

Samantha abre la boca para responder, pero no le sale nada.
**Texto común (los tres casos)**
Cheshire se da la vuelta y aparta unas ramas con ambas manos. Las hojas crujen y sueltan un olor a tierra húmeda.

(text-colour:purple)[Cheshire: ] —Bueno, basta de charla. Mira.

Detrás de los arbustos, el muro alto da paso a un tramo de valla metálica. Los alambres están retorcidos y rotos, y entre ellos se abre un hueco lo bastante grande para que pase una persona agachada.

(text-colour:purple)[Cheshire: ] —Tu salida, señorita —canturrea Cheshire, con una reverencia exagerada—. ¿Ves? Te dije que había un modo de salir.

Samantha mira el hueco. El corazón le late con fuerza. Después de todo, la salida estaba aquí, escondida entre unos arbustos.
**Enlace**
- «Salir por la valla»: va a `Salida Patio` (la afinidad +10 de la salida va en el enlace al epílogo, en `Salida Patio`).

## AÑADIDOS
<!-- Cada detalle sensorial nuevo de la narración enriquecida, uno por línea. "Ninguno" si no hay. -->
- «Las hojas crujen y sueltan un olor a tierra húmeda» (sonido y olor; los arbustos de HOS-04), en el texto común.

## DUDAS
<!-- Dudas de diseño abiertas (diseno-capitulos); generacion-pasaje añade las suyas, con 2-3 opciones. -->
Ninguna.
