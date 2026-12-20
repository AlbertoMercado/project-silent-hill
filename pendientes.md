# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-20, al cerrar la sesión de generacion-pasaje del cap. 4 (las 44 fichas, enriquecidas)._

**Abre con:** la revisión del autor de las fichas del cap. 4 (no es un rol de la IA: «aprobada» la pone el autor, `docs/ROLES.md`). Si prefiere hacerlo con ayuda, una sesión nueva, sin el contexto de la que redactó: `Rol: diseno-narrativo. Tarea: T-184` puede ir en paralelo (`tools/pendientes.py` la recomienda).

**Qué es:** leer en cada ficha de `diseno/cap4/fichas/` la «Narración enriquecida» y la lista de AÑADIDOS, quitar lo que no quiera y aprobarla: `estado: aprobada` y la fecha en `aprobacion:` (lo comprueba `python3 tools/comprobar_ficha.py`).

**Proceso:**
1. Leer las fichas en el orden del recorrido (`inicio`, `fuera-de-blackwood`, `valla-rota`, `valla-dibujo`, `campo-abierto`, `campo-cheshire`, `campo-dibujo-dado`/`negado`, `mirador`, `papeles*`, `lago*`, `fachada`, `cuenta-*`, `ataque`, `huida-cheshire`, `persecucion-*`, `mansion`, `epilogo`); las de datos y sin texto (`caminos-*`, `estado-inicial`, `mover`, `pullita`, `pullitas`, `llegada`, `codigo-erroneo`, `recapitulacion`, `charla*`) son rápidas.
2. Cambiar `estado:` a `aprobada` y poner `aprobacion: AAAA-MM-DD`. Comprobar: `python3 tools/comprobar_ficha.py diseno` y `tools/comprobar_flujo.sh`.
3. Con todo aprobado: `python3 tools/preparar_implementacion.py 4` y abrir `Rol: implementacion. Tarea: cap. 4`.

**Dónde se quedó:**
- **Cap. 4:** las 44 fichas en `enriquecida` (rama `capitulo-4`, subida; sin fusionar en `integration` la generación). Cada comentario de «Narración» dice qué texto es del autor y qué propuso la IA; cada AÑADIDOS, qué detalle sensorial es nuevo. Las de texto compartido (`recapitulacion` = cap. 3; la descripción del dibujo en `valla-dibujo` = cap. 3; el final común de `campo-cheshire`) llevan nota para implementacion (regla 7).
- **Abiertas:** T-038, T-177, T-183 (diseño: la persecución y DUDA-5), T-184 (canon: el enfermero), T-185 (avisos falsos de `revisar_texto.py`).
- **Ramas:** `capitulo-4` por delante de `integration` (fusión con aprobación del autor). `master` = `integration` de antes del 2026-12-18. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `regla-preparacion`, `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-177 | arquitectura | `tools/test_verdad.py` solo juega fragmentos de prueba (`tests/verdad/`). Añadir una prueba que compile los fragmentos reales de `shared/verdad/` y compruebe en Chromium que no pintan `tw-error`, que los corchetes de las acotaciones se ven y que la reacción del 2 sale con `_cheshire` en `"presente"` y en `"ausente"` (en T-175 se hizo a mano con un arnés provisional) | — | abierta |
| T-183 | diseno-capitulos | `diseno/cap4/diseno.md`, D4-27: añadir la decisión del autor (2026-12-18, precisada el 2026-12-20): en la persecución, cada ubicación muestra solo una línea breve de ubicación (sin la descripción ni lo que haya en ella: Cheshire, el papel, la huida del mirador), `_frag/cap4/llegada` y los caminos. Ya la recogen las fichas `fuera-de-blackwood`, `valla-rota`, `campo-abierto`, `mirador`, `papeles` y `lago`. De paso, marcar resuelta la DUDA-5 (frases del lago, en `lago-cheshire`, T-179 hecha) en la cabecera y en «Decisiones pendientes» | — | abierta |
| T-184 | diseno-narrativo | Canon del exterior (`bible/lugares/exterior.md`, EXT-04/EXT-05; `mundo.md`, figurantes): en la primera visita al mirador, un enfermero cualquiera del hospital que transportaba documentos huye ladera abajo y deja caer los papeles donde está la Verdad del cap. 4 (autor, 2026-12-20; ficha `diseno/cap4/fichas/mirador.md`). Figurante sin nombre ni papel; el texto no lo identifica | — | abierta |
| T-185 | arquitectura | `tools/revisar_texto.py` avisa «etiqueta de hablante sin dos puntos: «[Mujer]»», pero `bible/estilo.md` («Diálogo») y los caps. 2-3 escriben `(text-colour:#cece3b)[Mujer]` sin dos puntos. Que la regla acepte esa etiqueta (o que diseno-narrativo decida el formato) para no dar avisos falsos (ej.: `diseno/cap4/fichas/ataque.md`). Lo mismo con dos formas de `diseno/_plantilla.md` en la narración enriquecida: la condición en cursiva «*Con Cheshire:*» («falta espacio tras «:»») y el enlace «- «Recoger el papel»: …» («diálogo con guion»; ej.: `fuera-de-blackwood.md`, `valla-rota.md`), y la tabla con «(sube: sí)» en la primera columna («doble espacio»: quita el paréntesis como si fuera una macro; ej.: `caminos-campo.md`) | — | abierta |
