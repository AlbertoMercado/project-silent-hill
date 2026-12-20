# Pendientes entre roles

Tareas que pasan de un rol a otro. Reglas en `docs/ROLES.md`. Las dudas de canon (P-xx) viven en `bible/pendientes.md`.

Estados: `abierta` · `en curso` · `bloqueada` · `hecha`. Quien detecta algo fuera de su rol **lo añade aquí**; cada rol solo cierra las suyas. Cada tarea en una o dos frases; el detalle, en el diseño, la ficha o `docs/informes/`. Las tareas hechas están en `pendientes-archivo.md` (`python3 tools/pendientes.py --archivar` al cerrar la sesión).

## Siguiente sesión

_Actualizado: 2026-12-20, al cerrar la sesión de preparacion-pasaje del cap. 4 (las 44 fichas, preparadas)._

**Abre con:** `Rol: generacion-pasaje. Tarea: cap. 4, empezando por Inicio` (lo que sigue en el flujo del capítulo; `tools/pendientes.py` recomienda T-184, el canon del enfermero del mirador, que solo afecta a `mirador.md` y puede ir en otra sesión en paralelo).

**Qué es:** escribir la «Narración enriquecida» de las fichas del cap. 4, con AÑADIDOS y DUDAS, a partir de su «Narración».

**Proceso:**
1. Leer `docs/ROLES.md`, `prompts/roles/generacion-pasaje.md`, `bible/estilo.md`, `diseno/_plantilla.md` (formas admitidas, paso 3 bis del rol) y la ficha. El comentario de «Narración» dice qué partes son del autor y cuáles propuso la IA y aceptó él: las del autor se enriquecen sin sustituirlas; las de la IA admiten más trabajo. Rama `capitulo-4`.
2. Por ficha, en el orden del recorrido (`inicio`, `fuera-de-blackwood`, `valla-rota`, `valla-dibujo`, `campo-abierto`, `campo-cheshire`…): borrador con `python3 tools/rellenar_ficha.py`, `python3 tools/revisar_texto.py` a la copia y, con el visto bueno del autor, `--estado enriquecida`. Las fichas sin texto visible (`estado-inicial`, `mover`, `caminos-menu`) y las de datos (`caminos-*`, `pullitas`) se ven con el autor: pueden no necesitar enriquecerse.
3. Comprobaciones: `python3 tools/comprobar_ficha.py diseno`, `python3 tools/maquetar_texto.py <ficha>`, `tools/comprobar_flujo.sh` y `python3 tools/comprobar_rol.py generacion-pasaje --contra integration`.

**Dónde se quedó:**
- **Cap. 4:** las 44 fichas en `preparada` (rama `capitulo-4`, subida, sin fusionar en `integration`). La narración marca los casos con etiquetas en negrita («**Con Cheshire:**», «**Persecución (solo esto)**»); la enriquecida tiene que usar las formas de `diseno/_plantilla.md`.
- **Decisiones del autor de estas sesiones, ya en las fichas:** en la persecución, cada ubicación da una línea breve de ubicación (T-183 lo lleva al diseño); el enfermero que huye del mirador (T-184, canon); la «Recapitulación» repite el texto del cap. 3 y el final de «Campo Cheshire», la de «Valla Dibujo» y la de «Recapitulación» se comparten como fragmento (lo anota cada ficha para implementacion); el camino al campo abierto desde Fuera de Blackwood y Valla Rota «sube» (D4-27). T-179 hecha (frases del lago).
- **Abiertas:** T-038, T-177, T-183, T-184, T-185.
- **Ramas:** `capitulo-4` por delante de `integration` (fusión con aprobación del autor). `master` = `integration` de antes del 2026-12-18. Ramas fusionadas que siguen en GitHub y hay que borrar a mano (el proxy rechaza el borrado): `regla-preparacion`, `borrador-fragmento-2`, `borrador-f2-reaccion`, `cierre-fragmento-2`, `cierre-sesion-f2`, `verdad-f2-canon`, `verdad-f2-fichas`, `verdad-f2-narracion`, `verdad-f2-enriquecida`, `verdad-f2-aprobada`, `verdad-f2-implementacion`, `verdad-f2-temporal`, `web-ch3-prompts` y `web-ch2-marta-cutout`.
- **PR:** ninguna abierta.

| id | rol responsable | tarea | bloquea a | estado |
|---|---|---|---|---|
| T-038 | diseno-capitulos | Verdad en fragmentos desde el cap. 4 (M-11 y su tabla; P-002; P-11 = 6). **Cap. 4 hecho** (D4-17 a D4-20: un solo soporte, excepción del autor). Queda el reparto de los caps. 5-7: cada uno con al menos un soporte más de los fragmentos que reparte, compensar a quien sale del cap. 4 con 0 o 1, y el 6 legible en el cap. 7 para quien llegue con 5; el diseño lo demuestra con una tabla de recorridos. Se hace con el diseño de cada capítulo | — | abierta |
| T-177 | arquitectura | `tools/test_verdad.py` solo juega fragmentos de prueba (`tests/verdad/`). Añadir una prueba que compile los fragmentos reales de `shared/verdad/` y compruebe en Chromium que no pintan `tw-error`, que los corchetes de las acotaciones se ven y que la reacción del 2 sale con `_cheshire` en `"presente"` y en `"ausente"` (en T-175 se hizo a mano con un arnés provisional) | — | abierta |
| T-183 | diseno-capitulos | `diseno/cap4/diseno.md`, D4-27: añadir la decisión del autor (2026-12-18, precisada el 2026-12-20): en la persecución, cada ubicación muestra solo una línea breve de ubicación (sin la descripción ni lo que haya en ella: Cheshire, el papel, la huida del mirador), `_frag/cap4/llegada` y los caminos. Ya la recogen las fichas `fuera-de-blackwood`, `valla-rota`, `campo-abierto`, `mirador`, `papeles` y `lago`. De paso, marcar resuelta la DUDA-5 (frases del lago, en `lago-cheshire`, T-179 hecha) en la cabecera y en «Decisiones pendientes» | — | abierta |
| T-184 | diseno-narrativo | Canon del exterior (`bible/lugares/exterior.md`, EXT-04/EXT-05; `mundo.md`, figurantes): en la primera visita al mirador, un enfermero cualquiera del hospital que transportaba documentos huye ladera abajo y deja caer los papeles donde está la Verdad del cap. 4 (autor, 2026-12-20; ficha `diseno/cap4/fichas/mirador.md`). Figurante sin nombre ni papel; el texto no lo identifica | — | abierta |
| T-185 | arquitectura | `tools/revisar_texto.py` avisa «etiqueta de hablante sin dos puntos: «[Mujer]»», pero `bible/estilo.md` («Diálogo») y los caps. 2-3 escriben `(text-colour:#cece3b)[Mujer]` sin dos puntos. Que la regla acepte esa etiqueta (o que diseno-narrativo decida el formato) para no dar avisos falsos (ej.: `diseno/cap4/fichas/ataque.md`). Lo mismo con dos formas de `diseno/_plantilla.md` en la narración enriquecida: la condición en cursiva «*Con Cheshire:*» («falta espacio tras «:»») y el enlace «- «Recoger el papel»: …» («diálogo con guion»; ej.: `fuera-de-blackwood.md`, `valla-rota.md`), y la tabla con «(sube: sí)» en la primera columna («doble espacio»: quita el paréntesis como si fuera una macro; ej.: `caminos-campo.md`) | — | abierta |
