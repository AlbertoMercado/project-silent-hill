---
id: verdad/2/reaccion
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/2/reaccion
aprobacion: 2026-12-17
tipo: fragmento
personajes: [samantha, cheshire]
lugares: []
lee_estado: [_cheshire (temporal de quien muestra `_frag/verdad/reaccion`)]
escribe_estado: []
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-170, 2026-12-17). Pasaje: «_frag/verdad/2/reaccion», en shared/verdad/fragmento-2.twee (lo escribe implementacion).
De docs/VERDAD.md: el lector muestra la reacción solo tras una lectura completa; la reacción no escribe estado y no lee claves de ningún capítulo: quien la muestra define antes la temporal (como `_brazos` en el fragmento 1, T-069). La fila de la tabla de temporales es T-172 (arquitectura).
Canon: M-11, P-002 Parte 2 (el mechón sin nombrar), CHE-01, CHE-06, CHE-10, CHE-15; P2 y M-01 (ningún texto dice que Cheshire es Samantha); H-16.
Texto del autor y notas de editor (PROPUESTA, las decide el autor en T-171): diseno/verdad/_borrador-fragmento-2.md, «Reacción al terminar».
Siguiente paso: preparacion-pasaje («Narración», T-171). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Al parar la cinta, el pelo deja ver lo que nadie ha nombrado: Samantha mira a Cheshire jugar con el suyo, o se mira sus propios mechones.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Solo se ve tras escuchar el fragmento 2 completo; lo garantiza `_frag/verdad/reaccion`.
- Lo que pasa depende de `_cheshire` (ver «Variantes»). **Decisión de diseño (T-170):** la temporal se llama `_cheshire`, con `"presente"` o `"ausente"`; la define el pasaje de cierre del soporte según si Cheshire acompaña a Samantha en ese momento.
- **Con Cheshire:** Samantha se gira hacia ella; Cheshire está sentada, como ajena, jugando con su pelo; Samantha la estudia; Cheshire se detiene, la mira y dice «¿Qué ocurre?». Samantha aparta la mirada y dice «Nada». Cheshire no se lo cree, se acerca y pregunta por qué la miraba; Samantha lo niega. Cheshire medita, aparta la mirada, dice una frase ambigua y echa a andar (texto del autor, con las notas de editor por decidir).
- **Sin Cheshire:** Samantha se toca el pelo, se mira algunos mechones y murmura «¿Un tinte?».
- No cambia ningún estado y no tiene enlaces: lo que sigue es del capítulo.

## Detalles permitidos (opcional: si no se listan, solo detalles neutros)
- Los del texto del autor (borrador): Cheshire silba una melodía y se hace pequeños rizos con los dedos; corretea hasta ponerse delante.

## Prohibido
- Decir o insinuar de forma explícita que Cheshire es Samantha o que está en su cabeza (P2, M-01). Por eso se quitan las frases «Puedo saber lo que piensas, ¿sabes?» y «¿Cómo podrías saberlo?» del texto del autor (decidido por el autor, T-171).
- Nombrar el color del pelo (M-11).
- Lugares concretos («la salida», un rincón de una sala): la reacción sale igual en cualquier capítulo (como V-4 en el fragmento 1).
- Adelantar otros fragmentos o explicar la reacción.

## Tono
Con Cheshire: tensión leve, juego de miradas, Cheshire evasiva y burlona (CHE-06) con un instante de algo que calla. Sin Cheshire: extrañeza silenciosa.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `_cheshire` es `"presente"`: la escena con Cheshire.
- `_cheshire` es `"ausente"`: Samantha sola con su pelo y el «¿Un tinte?».

## Narración
<!-- Texto del autor (2026-12-17, `diseno/verdad/_borrador-fragmento-2.md`), preparado en T-171: ortografía y puntuación; caso 1 con las notas de editor: sin «Puedo saber lo que piensas, ¿sabes?» ni «¿Cómo podrías saberlo?» (autor, DUDA resuelta en T-171); «abstracta» → «difícil de leer»; «la pequeña compañía» → «su compañera»; «ajena e indiferente» → «ajena»; «escudriña los ojos» → «entorna los ojos»; «hacia la salida» → «echa a andar» (la reacción vale en cualquier capítulo). Caso 2: la reacción que dio el autor en la sesión de brainstorming («se toca su propio pelo y se mira algunos mechones, luego murmura «¿un tinte?»»).
Texto plano: la implementación lo traduce a Harlowe. -->
**Caso 1. Con Cheshire (`_cheshire` es `"presente"`)**
Samantha se gira hacia su compañera. Sentada, como ajena a todo, está Cheshire: silba una melodía mientras se pasa los dedos por el pelo, haciéndose pequeños rizos. Samantha entorna los ojos, tratando de estudiar cada detalle. Entonces Cheshire se detiene y se queda mirándola también.

(text-colour:purple)[Cheshire:] —¿Qué ocurre?

Samantha aparta la mirada para evitar sus ojos inquisitivos.

(text-colour:yellow)[Samantha:] —Nada.

Pero eso no parece convencer a la joven, que se incorpora y corretea hasta situarse delante de ella.

(text-colour:purple)[Cheshire:] —¿Nada? ¿Entonces por qué me estabas mirando?
(text-colour:yellow)[Samantha:] —No te miraba…

Cheshire parece meditar un momento; luego desvía la mirada.

(text-colour:purple)[Cheshire:] —No eres tan difícil de leer como crees…

Después de decir eso, se da la vuelta y echa a andar.
**Caso 2. Sin Cheshire (`_cheshire` es `"ausente"`)**
Samantha se lleva una mano al pelo. Separa algunos mechones entre los dedos y se los queda mirando.

(text-colour:yellow)[Samantha:] —¿Un tinte? —murmura.

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común (los dos casos)**
La cinta sisea unos segundos más, hasta que la grabadora se detiene con un clic seco.
**Caso 1. Con Cheshire (`_cheshire` es `"presente"`)**
Samantha se gira hacia su compañera. Sentada, como ajena a todo, está Cheshire: silba una melodía mientras se pasa los dedos por el pelo, haciéndose pequeños rizos. Samantha entorna los ojos, tratando de estudiar cada detalle. Entonces Cheshire se detiene y se queda mirándola también.

(text-colour:purple)[Cheshire: ] —¿Qué ocurre?

Samantha aparta la mirada para evitar sus ojos inquisitivos.

(text-colour:yellow)[Samantha:] —Nada.

Pero eso no parece convencer a la joven, que se incorpora y corretea, con un crujido de botas, hasta situarse delante de ella.

(text-colour:purple)[Cheshire: ] —¿Nada? ¿Entonces por qué me estabas mirando?
(text-colour:yellow)[Samantha:] —No te miraba…

Cheshire parece meditar un momento; luego desvía la mirada.

(text-colour:purple)[Cheshire: ] —No eres tan difícil de leer como crees…

Después de decir eso, se da la vuelta y echa a andar.
**Caso 2. Sin Cheshire (`_cheshire` es `"ausente"`)**
Samantha se lleva una mano al pelo. Separa algunos mechones entre los dedos; se le escurren despacio mientras se los queda mirando.

(text-colour:yellow)[Samantha:] —¿Un tinte? —murmura.

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- Texto común: «La cinta sisea unos segundos más, hasta que la grabadora se detiene con un clic seco.» (sonido; enlaza la cinta con la reacción).
- Caso 1: «con un crujido de botas» al correr Cheshire (sonido; las botas altas de cuero son canon, CHE-02).
- Caso 2: los mechones «se le escurren despacio» entre los dedos (tacto). Sin color: nadie lo nombra (M-11).
- Formato: la etiqueta de Cheshire pasa a `[Cheshire: ]`, con el espacio, como en `bible/estilo.md` y en los caps. 1-3.

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
- **El clic del texto común (resuelta, autor, 2026-12-17, T-173):** se queda en la reacción; el soporte del capítulo no narra que la cinta se para.
