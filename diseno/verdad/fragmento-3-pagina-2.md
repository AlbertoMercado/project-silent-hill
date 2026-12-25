---
id: verdad/3/pagina/2
capitulo: verdad
estado: implementada
pasaje: _frag/verdad/3/pagina/2
aprobacion: 2026-12-25
tipo: fragmento
personajes: [justin]
lugares: []
lee_estado: []
escribe_estado: []
salidas: []
longitud: corta
---
<!--
Esqueleto de diseno-capitulos (T-214, 2026-12-24). Pasaje: «_frag/verdad/3/pagina/2», en shared/verdad/fragmento-3.twee (lo escribe implementacion).
De docs/VERDAD.md: el lector común (shared/logic/verdad.twee) pagina, decide «completo» (llegar a la hoja 3) y suma la Verdad: la hoja no lee ni escribe estado.
Canon: M-11, P-002 Parte 3, SAM-15, JUS-01 (la sudadera), JUS-04; P2; N8 (bible/control-calidad.md).
Texto del autor, retoques aceptados (F3-8, F3-9) y notas de editor: diseno/verdad/_borrador-fragmento-3.md, «Hoja 2».
El marco (encontrar el diario y abrirlo) es del soporte de cada capítulo, no de esta hoja; el soporte no puede decir de quién es ni que hay un nombre detrás: se ve al cerrarlo, en la reacción (F3-13).
Siguiente paso: preparacion-pasaje («Narración», T-216). Comprobar: python3 tools/comprobar_ficha.py <ficha.md>
-->
## Objetivo narrativo (una frase)
Justin no puede dejar de dibujar a la chica ni de mirarla, y cuando ella se acerca, huye.

## Hechos obligatorios (lista; la IA no puede quitar ni cambiar ninguno)
- Es una página del **diario de Justin**: primera persona y en pasado (EST-01: documento). Contenedor `<div class="pagina-libro">`, como en los fragmentos 1 y 2.
- Los días siguientes, sus manos se mueven solas y dibujan aquella **figura felina**.
- **Hay algo que no consigue plasmar**, y por eso se fija cada vez más en ella: en clase, en los pasillos. **No se dice qué es** (F3-9): se paga en la hoja 3, son los ojos.
- No es consciente de que la observa hasta que las amigas de ella lo pillan: lo señalan y murmuran. Ella se gira; él aparta la mirada. Oye las risas, y también cómo ella regaña a sus amigas.
- Suena el timbre del final de la clase. Ella se levanta y va hacia él. Le entra el pánico: nunca ha sabido relacionarse con los demás. Se ajusta la **sudadera**, coge sus cuadernos y sale andando sin mirar.
- La hoja se cierra con **«No fue la única vez»** (F3-8, JUS-04).

## Prohibido
- Decir o insinuar que la chica es Samantha, o llamarla «Samantha» o «Cheshire»: solo «ella», «la chica» y la etiqueta `Chica:` (P2, F3-2).
- El **llavero** (CHE-16) y el mechón rosa: aún no existen.
- Las cicatrices de ella y lo que tapan los guantes; cualquier pista de heridas o de la muerte de Justin (JUS-05, N8).
- La palabra «acoso» y las etiquetas clínicas (M-07): se cuenta lo que hacen.
- Decir que lo que le falta al dibujo son los ojos.
- Subrayar que la sudadera y la salida sin mirar son las del chico de los caps. 3 y 4 (JUS-01, D4-34).
- Que mirarla resulte turbio: la mira porque el dibujo no le sale.
- Enlaces o macros de estado: la navegación es del lector y el cierre, del capítulo.

## Tono
Tímido y observador. Se fija en lo que dibujaría antes que en lo que siente, y no se compadece (voz: PROPUESTA del borrador). Tiene que sonar distinto de Hartmann. Es el respiro entre las otras dos hojas: corta y con algo de humor a su costa.

## Variantes (opcional: texto que cambia según el estado; qué variable y qué cambia)
Ninguna. Forma fija (M-11): el mismo texto en cualquier capítulo que muestre el fragmento 3.

## Narración
<!-- Texto del autor (2026-12-24, `diseno/verdad/_borrador-fragmento-3.md`), preparado en T-216 con los retoques F3-8 y F3-9, las notas de editor y la ortografía. Versión pulida aprobada por él (2026-12-25). Sin cabecera (autor).
Texto plano: la implementación lo traduce a Harlowe. -->
<div class="pagina-libro">
Los días siguientes no pude dejar de pensar en ella. Cada vez que tenía una hoja delante, mis manos se movían solas, dibujando aquella figura felina. Pero había algo que no conseguía plasmar. Así que me fijé cada vez más en ella. En clase, en los pasillos, en cualquier lugar donde nos cruzáramos.
No era ni siquiera consciente de que la observaba, hasta que un día sus amigas me pillaron mirando. Me di cuenta cuando las vi señalarme mientras murmuraban. Ella se giró hacia mí. No supe reaccionar; solo aparté la mirada. Escuché las risas entre murmullos, pero también cómo ella regañaba a sus amigas.
Cuando sonó el timbre que marcaba el final de la clase, ella se levantó y se acercó hacia mí. Me entró el pánico. Nunca había sabido cómo relacionarme con los demás. Solo me ajusté la sudadera, cogí mis cuadernos y salí andando sin mirar.
No fue la única vez.
</div>

## Narración enriquecida
<!-- Lo rellena generacion-pasaje a partir de "Narración". Lo aprueba el autor. -->
<div class="pagina-libro">
Los días siguientes no pude dejar de pensar en ella. Cada vez que tenía una hoja delante, aunque fuera la de los apuntes, mis manos se movían solas, dibujando aquella figura felina. Pero había algo que no conseguía plasmar. Así que me fijé cada vez más en ella. En clase, en los pasillos, en cualquier lugar donde nos cruzáramos.
No era ni siquiera consciente de que la observaba, hasta que un día sus amigas me pillaron mirando. Me di cuenta cuando las vi señalarme mientras murmuraban. Ella se giró hacia mí. No supe reaccionar; solo aparté la mirada. Escuché las risas entre murmullos, pero también cómo ella regañaba a sus amigas.
Cuando sonó el timbre que marcaba el final de la clase, ella se levantó y se acercó hacia mí. Me entró el pánico. Nunca había sabido cómo relacionarme con los demás. Solo me ajusté la sudadera, cogí mis cuadernos y salí andando sin mirar. Creo que me dejé un lápiz en la mesa.
No fue la única vez.
</div>

## AÑADIDOS
<!-- Lo rellena generacion-pasaje. -->
- «aunque fuera la de los apuntes» (detalle neutro, con algo de humor).
- «Creo que me dejé un lápiz en la mesa», al huir de la clase (hecho nuevo, elegido por el autor, 2026-12-25; ver DUDAS).

## DUDAS
<!-- Lo rellena generacion-pasaje. -->
- **Un toque de humor en la huida (resuelta, autor, 2026-12-25, T-218):** se añade «Creo que me dejé un lápiz en la mesa».
