# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-18, al cerrar la sesión de arquitectura sobre T-182._

**Abre con:** `Rol: preparacion-pasaje. Tarea: Campo Dibujo Dado y Campo Dibujo Negado (cap. 4)` (lo pidió el autor al cerrar la sesión anterior; `tools/pendientes.py` recomienda T-038, que no corre prisa).

**Qué es:** preparar las dos fichas de lo que pasa con el dibujo en el campo abierto: dárselo a Cheshire (lo abraza a escondidas y la acompaña) o negarse (se va furiosa y no vuelve).

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/preparacion-pasaje.md` (sección «Huecos», T-182), `diseno/cap4/fichas/campo-dibujo-dado.md`, `campo-dibujo-negado.md`, `campo-cheshire.md` (la escena anterior), `diseno/cap4/diseno.md` (D4-12) y `diseno/cap4/esquema-autor.md`. Canon: CHE-10, H-16 en `bible/hilos.md`. Rama `capitulo-4`, puesta al día con `integration`.
2. Pedir el texto al autor u ofrecerle un borrador con lo hablado (T-040 y el esquema: abrazar el dibujo con los ojos cerrados; «apáñatelas por tu cuenta, a ver cómo te va…»). Lo propuesto entra en la ficha con su visto bueno y se marca en el comentario de `narración`.
3. Comprobaciones: `python3 tools/comprobar_ficha.py diseno`, `python3 tools/maquetar_texto.py <ficha>`, `python3 tools/revisar_texto.py <ficha>`, `tools/comprobar_flujo.sh` y `python3 tools/comprobar_rol.py preparacion-pasaje --contra integration`.

**Dónde se quedó:**
- **Cap. 4, fichas preparadas:** `inicio`, `fuera-de-blackwood`, `valla-rota`, `valla-dibujo`, `campo-abierto` y `campo-cheshire`. Las demás siguen en esqueleto. Las cuatro frases de Cheshire en el lago son T-179. En la persecución, las ubicaciones no muestran su descripción (decisión del autor; va al diseño en T-183): aplicarlo también a las ubicaciones que falten.
- **Ramas:** `regla-preparacion` (T-182) subida; `capitulo-4` = `integration` (`bebd168`) si el autor no ha fusionado aún T-182. `master` = `integration` de antes del 2026-12-18. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-177 | arquitectura | `tools/test_verdad.py` solo juega fragmentos de prueba (`tests/verdad/`). Añadir una prueba que compile los fragmentos reales de `shared/verdad/` y compruebe en Chromium que no pintan `tw-error`, que los corchetes de las acotaciones se ven y que la reacción del 2 sale con `_cheshire` en `"presente"` y en `"ausente"` (en T-175 se hizo a mano con un arnés provisional) | — | abierta |
| T-183 | diseno-capitulos | `diseno/cap4/diseno.md`, D4-27: añadir la decisión del autor (2026-12-18, precisada el 2026-12-20): en la persecución, cada ubicación muestra solo una línea breve de ubicación (sin la descripción ni lo que haya en ella: Cheshire, el papel, la huida del mirador), `_frag/cap4/llegada` y los caminos. Ya la recogen las fichas `fuera-de-blackwood`, `valla-rota`, `campo-abierto`, `mirador`, `papeles` y `lago`. De paso, marcar resuelta la DUDA-5 (frases del lago, en `lago-cheshire`, T-179 hecha) en la cabecera y en «Decisiones pendientes» | — | abierta |
| T-184 | diseno-narrativo | Canon del exterior (`bible/lugares/exterior.md`, EXT-04/EXT-05; `mundo.md`, figurantes): en la primera visita al mirador, un enfermero cualquiera del hospital que transportaba documentos huye ladera abajo y deja caer los papeles donde está la Verdad del cap. 4 (autor, 2026-12-20; ficha `diseno/cap4/fichas/mirador.md`). Figurante sin nombre ni papel; el texto no lo identifica | — | abierta |
| T-185 | arquitectura | `tools/revisar_texto.py` avisa «etiqueta de hablante sin dos puntos: «[Mujer]»», pero `bible/estilo.md` («Diálogo») y los caps. 2-3 escriben `(text-colour:#cece3b)[Mujer]` sin dos puntos. Que la regla acepte esa etiqueta (o que diseno-narrativo decida el formato) para no dar avisos falsos (ej.: `diseno/cap4/fichas/ataque.md`) | — | abierta |
