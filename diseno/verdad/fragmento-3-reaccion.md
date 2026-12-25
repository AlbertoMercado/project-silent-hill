---
id: verdad/3/reaccion
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/3/reaccion
aprobacion: 2026-12-25
tipo: fragmento
personajes: [samantha, cheshire]
lugares: []
lee_estado: [_cheshire y _charlas_dibujo (temporales de quien muestra `_frag/verdad/reaccion`)]
escribe_estado: []
salidas: []
longitud: media
---
<!--
Esqueleto de diseno-capitulos (T-214, 2026-12-24). Pasaje: «_frag/verdad/3/reaccion», en shared/verdad/fragmento-3.twee (lo escribe implementacion).
De docs/VERDAD.md: el lector muestra la reacción solo tras una lectura completa; no escribe estado ni lee claves de ningún capítulo: quien la muestra define antes las temporales. La fila de la tabla es T-217 (arquitectura).
Canon: M-11, P-002 Parte 3, JUS-02, JUS-03, CHE-06, CHE-15, H-16; P2 y M-01 (ningún texto dice que Cheshire es Samantha). Las charlas: D4-14 (_frag/cap4/charla).
Texto del autor y texto montado que aceptó (2026-12-24): diseno/verdad/_borrador-fragmento-3.md, «Reacción al terminar».
Siguiente paso: preparacion-pasaje («Narración», T-216). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Al cerrar el diario, el nombre de Justin le remueve algo a Samantha, y Cheshire esquiva la pregunta de quién es.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Solo se ve tras leer el fragmento 3 completo; lo garantiza `_frag/verdad/reaccion`.
- **Siempre:** Samantha cierra el diario, ve el nombre de Justin **en la parte de atrás** (F3-13, JUS-02) y **lo repasa con los dedos** (autor). Es la primera vez que se lee. No le dice nada y, sin embargo, le cuesta apartar la mano.
- **Con Cheshire,** Samantha le pregunta (ver «Variantes»). Cheshire la mira y parpadea un par de veces, mira el diario y vuelve a mirar a Samantha: **«¿Eso importa?»** (autor). Samantha no sabe qué contestar, y Cheshire ya mira hacia otro lado.
- **Sin Cheshire:** Samantha vuelve a abrir el diario, busca la descripción de la chica y murmura «¿Es… ella?».
- No cambia ningún estado y no tiene enlaces: lo que sigue es del capítulo.
- **Decisión de diseño (T-214):** además de `_cheshire` (`"presente"` o `"ausente"`, como en el fragmento 2), la reacción lee `_charlas_dibujo`: `"completas"` si tuvieron las tres charlas del cap. 4 (`charlas_cap4` = 3) o `"incompletas"` con 0, 1 o 2. Las define el pasaje de cierre del soporte.

## Prohibido
- Que Samantha piense en sí misma, o que se diga o insinúe que Cheshire es ella (P2, M-01).
- Que Cheshire confirme, niegue o explique nada, o que Samantha recuerde a Justin (JUS-05).
- Explicar por qué le importa el nombre.
- Lugares concretos: la reacción sale igual en cualquier capítulo.
- Adelantar otros fragmentos.

## Tono
Silencio y extrañeza. Cheshire, sin burla: por una vez tarda en contestar.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
- `_cheshire` es `"presente"` y `_charlas_dibujo` es `"completas"`: «Él es quien hizo el dibujo, entonces, ¿verdad?».
- `_cheshire` es `"presente"` y `_charlas_dibujo` es `"incompletas"`: le pregunta si el diario habla de ella y quién es el chico.
- La respuesta de Cheshire es la misma en las dos.
- `_cheshire` es `"ausente"`: Samantha sola; las charlas no cambian nada.

## Narración
<!-- Preparado en T-216 (2026-12-24) con el texto montado que aceptó el autor (`diseno/verdad/_borrador-fragmento-3.md`).
Del autor: repasar el nombre con los dedos, la pregunta por el dibujo, las dos preguntas sin las charlas, el parpadeo, las miradas y «¿Eso importa?».
De la IA, aceptado por él: «No le dice nada y, sin embargo, le cuesta apartar la mano», el gesto de levantar el diario, las dos frases del cierre y la versión sin Cheshire.
Cambio del autor (2026-12-25, T-222): el nombre, en la parte de atrás y no como firma; las dos frases nuevas las propuso la IA y las aprobó él.
Texto plano: la implementación lo traduce a Harlowe. -->
**Texto común (todos los casos)**
Samantha cierra el diario. Al darle la vuelta, ve un nombre escrito a lápiz en la parte de atrás, en una esquina: Justin. Lo repasa con la yema de los dedos, despacio, letra a letra. No le dice nada y, sin embargo, le cuesta apartar la mano.
**Caso 1. Con Cheshire y las tres charlas (`_cheshire` es `"presente"`, `_charlas_dibujo` es `"completas"`)**

(text-colour:yellow)[Samantha:] —Él es quien hizo el dibujo, entonces, ¿verdad?

**Caso 2. Con Cheshire, sin las tres charlas (`_cheshire` es `"presente"`, `_charlas_dibujo` es `"incompletas"`)**

(text-colour:yellow)[Samantha:] —¿Habla de ti? —Levanta el diario—. ¿Quién es este chico?

**Casos 1 y 2. La respuesta**
Cheshire la mira y parpadea un par de veces. Luego mira el diario, y de nuevo a Samantha.

(text-colour:purple)[Cheshire: ] —¿Eso importa?

Samantha no sabe qué contestar. Cheshire ya está mirando hacia otro lado.
**Caso 3. Sin Cheshire (`_cheshire` es `"ausente"`)**
Vuelve a abrirlo y busca a la chica de las puntas descoloridas y los guantes hasta el codo.

(text-colour:yellow)[Samantha:] —¿Es… ella?

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
**Texto común (todos los casos)**
Samantha cierra el diario. Al darle la vuelta, ve un nombre escrito a lápiz en la parte de atrás, en una esquina: Justin. Lo repasa con la yema de los dedos, despacio, letra a letra; el trazo ha dejado un surco leve en la tapa. No le dice nada y, sin embargo, le cuesta apartar la mano.
**Caso 1. Con Cheshire y las tres charlas (`_cheshire` es `"presente"`, `_charlas_dibujo` es `"completas"`)**

(text-colour:yellow)[Samantha:] —Él es quien hizo el dibujo, entonces, ¿verdad?

**Caso 2. Con Cheshire, sin las tres charlas (`_cheshire` es `"presente"`, `_charlas_dibujo` es `"incompletas"`)**

(text-colour:yellow)[Samantha:] —¿Habla de ti? —Levanta el diario—. ¿Quién es este chico?

**Casos 1 y 2. La respuesta**
Cheshire la mira y parpadea un par de veces. Luego mira el diario, y de nuevo a Samantha.

(text-colour:purple)[Cheshire: ] —¿Eso importa?

Samantha no sabe qué contestar. Cheshire ya está mirando hacia otro lado.
**Caso 3. Sin Cheshire (`_cheshire` es `"ausente"`)**
Vuelve a abrirlo y busca, con un crujido de hojas, a la chica de las puntas descoloridas y los guantes hasta el codo.

(text-colour:yellow)[Samantha:] —¿Es… ella?

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- Texto común: «el trazo ha dejado un surco leve en la tapa» (tacto).
- Caso 3: «con un crujido de hojas», al volver a abrir el diario (sonido).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
Ninguna.
