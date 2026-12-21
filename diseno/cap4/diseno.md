# Diseño del capítulo 4 — El exterior

> Rol: diseno-capitulos (T-168). Parte del esquema literal del autor, `diseno/cap4/esquema-autor.md` (no es una ficha), y de la versión ordenada de `diseno/_borrador-estructura-caps4-7.md` («Cap. 4», ACORDADO por el autor el 2026-12-16). Incluye T-038 (Verdad desde el cap. 4), T-040 (siembra de H-16) y T-076 (reacción `incompleto` y añadido del cap. 4 al código).
> No hay `.twee` de partida: el capítulo es nuevo. Las tablas «Pasajes» y «Transiciones» y el grafo se comprobarán con `python3 tools/comprobar_grafo.py 4` cuando exista `Capitulo 4/fuente/`.
> **Estado: diseño aprobado por el autor el 2026-12-17** (todas las decisiones, también las del rol). No queda ninguna decisión pendiente: los comentarios del lago (DUDA-5) se resolvieron en T-179 (2026-12-20) y el canon de DUDA-7 a DUDA-9 entró en T-178 (M-08, M-09, `bible/lugares/exterior.md`).

## Objetivo del capítulo

Samantha sale por fin de Blackwood y descubre que fuera no hay adónde ir: el hospital está en una isla envuelta en niebla, al anochecer, y la única salida es una mansión en lo alto que le resulta extraña. Por el camino encuentra a Cheshire buscando algo con ansiedad: el dibujo felino. Si se lo da, Cheshire la acompaña y la deja ver, sin explicarlo, que guarda algo que le importa (H-16). Si se detiene en unos papeles tirados, recibe la siguiente pieza de su pasado. Si se entretiene ante la mansión, la mujer de la planta 3 la alcanza.

## Información que debe aparecer

- **Cheshire pide la clave**, y reacciona al código, como en el cap. 3 (D-32 del cap. 3): `Recapitulación` y las reacciones comunes. Nuevas desde el cap. 4: `incompleto` (ficha común, T-076) y el añadido del cap. 4 que dice qué pieza falla (`_frag/cap4/codigo/erroneo`, T-076).
- **El exterior es una isla, al anochecer, con niebla sobre el agua** (borrador, «El exterior es una isla»; EXT-01, EXT-02). No se explica por qué el hospital está en una isla (M-07).
- **Blackwood se ve** desde los dos puntos de partida (pegados al edificio) y desde el mirador.
- **No hay adónde ir:** desde el `Mirador` se ven el hospital, el agua y la niebla que oculta la otra orilla, y en lo alto **la mansión**, con las luces encendidas, que a Samantha le resulta extraña.
- **Cheshire buscando algo, ansiosa,** en el `Campo Abierto` («¿Dónde está? ¿Dónde está?…»), sin decir qué busca (H-16, sin explicarlo).
- **El dibujo felino** (JUS-01, D-22 del cap. 3): Cheshire lo exige si lo ve; si se lo dan, lo mira, se gira y Samantha la ve abrazarlo con los ojos cerrados (T-040, H-16). Nada se explica.
- **Las tres charlas sobre el dibujo**, si Cheshire acompaña: «¿Quién más va a ser? ¿Acaso resulto poco llamativa?»; la pregunta por el chico (o «No… fue otra persona…»); «No me subestimes».
- **El soporte de la Verdad del exterior** (T-038, excepción del autor: uno solo): papeles tirados ladera abajo del mirador. Con 0 fragmentos, el expediente (F1) y la reacción de los brazos (V-4); con 1, la grabadora (F2), que Samantha pone en marcha, y la reacción del pelo (`_cheshire`).
- **La cuenta atrás, sin números:** si Samantha no entra en la mansión, cada interacción da un indicio de que algo no va bien (ruidos, sentirse observada, la hierba que se mueve), y Cheshire, si acompaña, cada vez más alterada.
- **La mujer de la planta 3 la alcanza** si la cuenta se agota (MUJ-01, MUJ-02; MUJ-04: no se aclara qué es). Con Cheshire, la mujer se enfurece con ella («¡Tú!», «¡Fuera!»), nunca palabras que insinúen que las dos son Samantha (MUJ-05, CHE-09).
- **Samantha entra en la mansión** (`Mansión`), sola, con Cheshire, tras la huida con ella o tras la persecución.
- **El código de salida, dentro de la ficción, en el `Epílogo`** (M-04; autor, 2026-12-17): una habitación oscura, el chico de la sudadera dibujando, y el dibujo que deja sobre la mesa es el código (D4-34).

## Decisiones importantes

Las decisiones del autor vienen del esquema (mensajes 1 a 9) y del borrador (ACORDADO). Las del rol llevan «(rol)».

### Generales
- **D4-01 El capítulo es un exterior explorable con siete ubicaciones** que se pueden revisitar: `Fuera de Blackwood`, `Valla Rota`, `Campo Abierto`, `Mirador`, `Papeles`, `Lago` y `Fachada` (esquema, mensaje 1; borrador, «Mapa del exterior»). No hay hub: cada ubicación enlaza con sus vecinas del mapa (D4-03).
- **D4-02 (rol) Nombres de los pasajes.** `Fuera de Blackwood` en vez de «Puerta principal» para no confundirlo con el pasaje del cap. 3; los demás, como en el borrador.
- **G-4 sigue vigente** (inventario): el cuchillo y el dibujo se conservan salvo lo que diga este diseño. El cuchillo **no se puede usar** en el ataque (borrador, «La sombra»): no aparece ninguna opción con él.

### Estado de entrada
- **D4-04 Lo que lee del código** (`$estado's registro`, `docs/CODIGO-ENCADENADO.md` §3): `salida_cap3` (punto de partida), `escalera_cap3` (Cheshire en la valla), `dibujo` (inventario), `cuchillo` y `cuchillo_cap2` (inventario y `_brazos`), `justin_cap3` (charla 2) y la Verdad (`$estado's verdad`). La cordura sale de C y la afinidad de A (25, 40, 60 o 75).
- **D4-05 (rol) `desconocido`:** `escalera_cap3` desconocido (versión de 14 posiciones del cap. 3) se lee como `sin_visitar`: Cheshire no espera en la valla y no hay −5. *Porqué:* es el valor neutro; no se inventa una decisión que el jugador no tomó (regla de lectura 5). `cuchillo_cap2` desconocido cuenta como «no» para `_brazos` (como D-15 del cap. 3).
- **D4-06 Inventario al empezar** (`_frag/cap4/estado_inicial`): «Cuchillo» si `cuchillo` es guardado o usado; «Dibujo» si `dibujo` es si.

### El mapa y el movimiento
- **D4-03 Mapa** (autor, «Mapa del exterior»). Distancia a la fachada entre paréntesis:

| ubicación | lleva a |
|---|---|
| Fuera de Blackwood (3) | Campo Abierto, Valla Rota |
| Valla Rota (3) | Campo Abierto, Fuera de Blackwood |
| Campo Abierto (2) | Fuera de Blackwood, Valla Rota, Mirador, Lago |
| Mirador (1) | Campo Abierto, Fachada, Papeles |
| Papeles (2) | Mirador (sin salida) |
| Lago (1) | Campo Abierto, Fachada |
| Fachada (0) | Mirador, Lago, y entrar en la mansión |

- **D4-07 (rol) Un menú de caminos por ubicación,** pintado con un bucle (regla 6): cada ubicación muestra su tabla `_datos/cap4/caminos/<ubicación>` (texto del enlace, pasaje de destino y si **sube** hacia la mansión) y `_frag/cap4/caminos` pinta los enlaces. *Porqué de una tabla por ubicación:* `comprobar_grafo.py` lee como enlaces los valores «pasaje» de las tablas que muestra cada pasaje; con una sola tabla, cada ubicación parecería enlazar con todas.
- **D4-08 (rol) Todo lo que pasa al moverse va en el enlace** (regla 4), en `_frag/cap4/mover`, que llaman los enlaces de `_frag/cap4/caminos`: la pullita y su −5, la charla disponible, el paso de la cuenta atrás, el ataque de la persecución, el lago (vuelve a dejar beber al salir) y `c4's lugar`. Deja en `c4's aviso` lo que la ubicación de destino tiene que contar al llegar, y la ubicación lo muestra con `_frag/cap4/llegada`. *Porqué:* las ubicaciones se revisitan; ninguna puede cambiar estado al entrar salvo con una guarda de primera vez.
- **D4-09 (rol) Las pistas del camino están en el texto de los enlaces:** los que acercan a la mansión **suben** («Subir hacia…»), los demás bajan, bordean o se meten ladera abajo (borrador, «Pistas para la persecución»). Las descripciones de cada ubicación repiten dónde quedan las luces de la mansión.

### Cheshire, el dibujo y la valla (T-040)
- **D4-10 Valla Rota** (autor, mensajes 1, 2 y 3):
  - **Empezar aquí** (`salida_cap3` patio): Cheshire junto a Samantha, respira hondo, sonríe, «ahora solo hay que seguir adelante», y se va corriendo entre risas. Afinidad **+5** (en `Inicio`, guarda de primera vez).
  - **Llegar desde fuera** con `salida_cap3` puerta y `escalera_cap3` visitada, **antes de haber pasado por el campo abierto:** Cheshire se sorprende («¿por dónde has salido?»), con fastidio dice que lo importante es que esté fuera y se va corriendo, «hay que seguir adelante». Afinidad **−5** (guarda de primera vez: `c4's cheshire` pasa de en_valla a adelante). Si la escalera no se visitó, o ya pasó por el campo, en la valla no hay nadie.
- **D4-11 El dibujo está en la valla** para quien no lo lleva (autor, mensaje 2, respuesta 4): se encuentra si en esa visita Cheshire no está en la valla **y**, si Samantha la vio en la valla (al empezar o al llegar), ya la ha visto buscando en el campo abierto. Se recoge con un enlace («Recoger el papel»), que lleva a `Valla Dibujo`: Samantha lo reconoce. **(rol, riesgo 4 del borrador)** No se dice cómo llegó allí ni por qué lo tenía Cheshire si Samantha no lo cogió en el cap. 3 (M-07, CHE-10).
- **D4-12 Campo Abierto** (autor): al llegar, Cheshire busca, ansiosa, si no acompaña ni se fue. «Acercarse a Cheshire» es opcional (`Campo Cheshire`):
  - **sin el dibujo:** pequeña discusión, Samantha le dice que no pierda el tiempo. Afinidad **−10**. **(rol)** Solo una vez: después, sin el dibujo, la opción ya no sale (Cheshire no le hace caso). *Porqué:* repetir la discusión restaría −10 cada vez por pulsar el mismo enlace.
  - **con el dibujo:** Cheshire lo ve sobresalir del bolsillo y prácticamente exige que se lo dé. Dos opciones:
    - **dárselo** (`Campo Dibujo Dado`): **+10**; el dibujo sale del inventario; Cheshire lo mira, se gira y Samantha, extrañada, se asoma y la ve abrazarlo con los ojos cerrados (T-040). Desde aquí acompaña;
    - **negarse** (`Campo Dibujo Negado`): **−20**; Cheshire se va furiosa («apáñatelas por tu cuenta, a ver cómo te va…») y no vuelve en el capítulo. El dibujo se queda en el inventario.
  - **Cheshire sigue buscando** hasta que recibe el dibujo, se le niega o Samantha no entra en la mansión (D4-21).
- **D4-13 Sin el dibujo,** Cheshire no acompaña ni da pistas (borrador, «Sin el dibujo»).

### Charlas, pullitas y el lago (con Cheshire)
- **D4-14 Charlas** (autor, mensajes 2 y 3): al llegar a una ubicación **en la que no han estado juntas**, aparece «Hablar con Cheshire» mientras queden diálogos. Tres, en orden, **+5** cada uno. Solo se ofrece una charla por llegada. **(rol)** «No repetida» se cuenta desde que Cheshire acompaña (`c4's lugares` con_cheshire), no desde la primera visita de Samantha. *Porqué:* si contara la primera visita, quien explora antes de dar el dibujo se quedaría sin charlas, y el autor no quiere premiar ni castigar explorar («es que las dos van caminando juntas»).
  - **Charla 2:** con `justin_cap3` distinto de `sin_visitar`, Samantha le dice que vio al chico dibujando; si no, le pregunta si lo dibujó ella misma.
- **D4-15 Pullitas** (autor): al **repetir** una ubicación con Cheshire, una frase sencilla («¿Otra vez?», «¿Qué se supone que esperas encontrar?»), sacada de `_datos/cap4/pullitas` (regla 6). Sale cada vez; resta **−5 una sola vez por ubicación**. También en el campo abierto (mensaje 5).
  - **(rol, riesgo 1 del borrador) La vuelta de `Papeles` al `Mirador` no cuenta como repetición,** ni para la pullita ni para la impaciencia. *Porqué:* los papeles no tienen otra salida; si contara, leer la Verdad con Cheshire costaría una pullita por obligación del mapa, no por una decisión.
- **D4-16 El lago con Cheshire** (autor, mensaje 2, respuesta 10): no tiene pullita y llegar no suma ni resta. Cheshire suelta un comentario distinto según el **tramo** de la afinidad en ese momento (`_frag/cap4/lago/cheshire`, cuatro variantes).

### Verdad (T-038, T-027 del cap. 3)
- **D4-17 Un solo soporte en el exterior: `Papeles`** (autor, mensaje 2, respuesta 2). Muestra el siguiente fragmento sin leer (M-11), con su forma fija:
  - **0 fragmentos:** el expediente de Hartmann, tirado entre los papeles (F1);
  - **1 fragmento:** una grabadora entre los papeles (F2). El enlace es «Inspeccionar la grabadora», y la primera página de la lectura empieza con la línea en que Samantha pulsa el botón (autor, borrador del fragmento 2). La reacción ya narra que la cinta se para (`docs/VERDAD.md` §5).
- **D4-18 (rol) Un fragmento como mucho en el capítulo:** tras una lectura **completa**, los papeles ya no ofrecen otra (`c4's papeles` leidos). Leer a medias deja volver a abrir (empieza en la página 1, V-2). *Porqué:* el lector muestra siempre el siguiente fragmento; sin esto, quien llega con 0 podría leer el 1 y el 2 en el mismo sitio, y el autor quiere uno solo en el exterior.
- **D4-19 La reacción** (`Papeles Cierre`, con `_frag/verdad/reaccion`): el cierre define `_brazos` (fragmento 1: «marcados» si `cuchillo_cap2` es utilizado o entregado, o `cuchillo` es usado o perdido; si no, «limpios»: D-15 del cap. 3, SAM-14) y `_cheshire` (fragmento 2: «presente» si Cheshire acompaña). Las dos siempre, porque en el cap. 4 se puede leer cualquiera de los dos (`docs/VERDAD.md` §2).
- **D4-20 (rol) Leer la Verdad completa resta −5 de afinidad, siempre** (como V-3 del cap. 3), una vez. *Porqué:* Cheshire nota que Samantha busca lo que ella calla, esté o no delante (M-08). *Descartado:* restar también por desviarse a los papeles con Cheshire al lado, que sumaría dos −5 por la misma decisión.
- **Recorridos de la Verdad** (mínimo de T-038; excepción del autor en el exterior):

| fragmentos al entrar | soporte disponible | fragmentos al salir |
|---|---|---|
| 0 | Papeles: F1 (expediente) | 0 o 1 |
| 1 | Papeles: F2 (grabadora) | 1 o 2 |

  Quien llega con 0 sale con 1 como mucho; la mansión (cap. 5) y el instituto (cap. 6) tendrán más soportes que fragmentos y lo compensan (T-038, abierta para esos capítulos).

### Cuenta atrás, ataque y persecución
- **D4-21 La cuenta empieza al no entrar en la mansión** (autor): el primer enlace de la `Fachada` que no es entrar pone `c4's fase` en cuenta. Ver la mansión desde el mirador no la pone en marcha.
  - **Si Cheshire seguía buscando, se va** (autor, 2026-12-21): ese mismo enlace pone `c4's cheshire` en se_fue. En el `Campo Abierto` ya no está; quedan las huellas de su búsqueda (el texto de «Cheshire acompaña o se fue» de la ficha). Sin texto propio ni coste de afinidad. *Porqué:* Samantha pasó de largo y perdió la ocasión de darle el dibujo; sin esto, en plena cuenta podía volver al campo y dárselo (+10). **(rol)** Sin coste: ya pierde el +10 del dibujo y las charlas. El dibujo, si lo lleva, se queda en el inventario y el registro lo apunta como «si» (D4-32). Para llegar a la fachada hay que pasar por el campo (D4-03), así que al empezar la cuenta Cheshire solo puede estar buscando, acompañando o ida.
- **D4-22 Qué gasta un paso** (autor, mensajes 8 y 9): **cada interacción** desde entonces: moverse (también el primer movimiento que sale de la fachada), beber en el lago, la charla con Cheshire y leer los papeles. **(rol)** Leer gasta el paso **al cerrar** la lectura (una lectura es una interacción, la pagine como la pagine).
- **D4-23 Los indicios** (autor, mensaje 7): el paso 1, 2 y 3 muestran `_frag/cap4/cuenta/1`, `/2` y `/3` (ruidos lejanos; sentirse observada; la hierba que se mueve), con la variante de Cheshire dentro (incita a ir a la mansión; más alterada; pide no seguir hacia atrás). En el lago, el indicio lleva además el reflejo (`_frag/cap4/lago/reflejo`: algo se mueve en el agua, detrás de Samantha; N1: el agua muestra, nunca explica). **(rol, riesgo 3 del borrador)** Un fragmento por paso, no por ubicación.
- **D4-24 Con Cheshire, al no entrar,** Cheshire la alcanza en el pasaje siguiente, le pregunta por qué retrocede y sigue con ella: **−5**, una vez (autor, mensaje 3).
- **D4-25 La fachada durante la cuenta** (autor): volver deja entrar y termina el capítulo sin ataque, y da el indicio del paso que toque. **(rol)** Llegar a la fachada nunca provoca el ataque: si ese paso es el cuarto, se muestra el indicio 3 y se puede entrar. *Porqué:* el autor dijo que volver a la fachada termina «sin ataque»; si el ataque pudiera saltar justo al llegar, volver no serviría.
- **D4-26 El paso 4 es el ataque ineludible** (`Ataque`): la cordura baja **−1 siempre**, también con Cheshire (autor, mensaje 8: ella interviene después). El −1 va en el enlace que lleva a `Ataque` (D-05: el texto se ve completo con la cordura nueva). Con cordura 1, el desvío común lleva al Game Over.
  - **Con Cheshire:** se tira contra la mujer bufando (el bufido de la charla 3), la mujer se enfurece con ella («¡Tú!», «¡Fuera!»), trifulca, y Cheshire tira de Samantha: «¡Vamos, corre!». `Huida Cheshire` las muestra cruzando todo hasta la mansión, donde Cheshire grita «¡No queda más remedio, nos refugiaremos allí!». Fin del capítulo, sin persecución.
  - **Sola:** se la quita de encima y huye gritando «¡Déjame en paz!». Empieza la **persecución** (`c4's fase` persecucion).
- **D4-27 Persecución** (autor; rol en el detalle): desde `Ataque`, y en cada ubicación mientras dure, solo hay caminos (no se bebe, no se lee, no hay charlas). Un camino que **acerca** a la fachada (distancia menor, D4-03) no penaliza (`_frag/cap4/persecucion/huida`); uno que no acerca es un **ataque nuevo, −1** en el enlace (`_frag/cap4/persecucion/ataque`). En la fachada solo queda entrar. `Campo Abierto` → `Lago` **acerca** (autor, 2026-12-17): desde el lago se sube a la fachada sin volver al campo. *Regla del autor:* un camino acerca si desde allí no hace falta volver atrás para llegar a la mansión; si hay que volver, cuenta como ataque.
  - **Qué muestra cada ubicación en la persecución** (autor, 2026-12-18; precisado el 2026-12-20): solo una línea breve de ubicación, sin la descripción ni lo que haya en ella (Cheshire, los papeles, la huida del mirador), luego `_frag/cap4/llegada` y los caminos. En `Papeles`, la línea dice que no es momento de leer. *Porqué:* la persecución es huida; el texto largo frena al jugador justo cuando cada enlace cuenta. Lo recogen las fichas `fuera-de-blackwood`, `valla-rota`, `campo-abierto`, `mirador`, `papeles` y `lago`.

### Cordura
- **Restan (−1):** cada ataque (D4-26, D4-27). Nada más.
- **Suben (+1, hasta 4):** beber en el lago, una vez por visita (autor). El +1 va en el enlace «Beber» (regla 4). No se puede beber en la persecución.

### Afinidad con Cheshire
- **D4-28 Qué la mueve en el cap. 4.** Pasos de M-08, también el paso «muy grave» (−20) del dibujo.

| dónde | decisión | valor | porqué |
|---|---|---|---|
| Inicio (salió por el patio) | empezar junto a ella en la valla | +5 | autor, mensaje 2 |
| Valla Rota (salió por la puerta, con la escalera visitada, antes del campo) | encontrarla en la valla | −5 | decepcionada: no la siguió (autor) |
| Campo Cheshire | discutir sin el dibujo (una vez) | −10 | autor, mensaje 3 |
| Campo Cheshire | darle el dibujo | +10 | autor |
| Campo Cheshire | negarle el dibujo | −20 | autor; M-08 |
| cualquier ubicación nueva con ella | cada charla (tres) | +5 | autor |
| repetir una ubicación con ella (salvo el lago y la vuelta de los papeles) | pullita, una vez por ubicación | −5 | autor; D4-15 |
| Fachada, con ella | no entrar | −5 | autor, D4-24 |
| Papeles | leer el fragmento completo | −5 | (rol), D4-20 |

- **Rango del cap. 4** (antes de acotar a 0-100):
  - **Máximo, +30:** empieza en la valla (+5), le da el dibujo (+10) y tiene las tres charlas (+15), sin repetir ubicaciones con ella, sin leer y entrando a la primera.
  - **Mínimo, −40 sin ella:** la encuentra en la valla (−5), discute (−10), vuelve con el dibujo y se lo niega (−20) y lee (−5). **Con ella, −45:** valla −5, discusión −10, dibujo +10, pullitas en seis ubicaciones −30, no entrar −5, leer −5.
- **T-038, aliada con la Verdad:** existe. Desde aliada (75), salir por el patio (+5), darle el dibujo (+10), dos charlas (+10) y leer los papeles (−5) deja 95: aliada y un fragmento más. Desde cómplice (60), el mismo recorrido con las tres charlas llega a 85.

### Estado del capítulo
- **D4-29 (rol) `$estado's cap4`** (regla 5). Lo crea `_frag/cap4/estado_inicial`.

| clave | valores | al empezar | la cambian |
|---|---|---|---|
| `lugar` | fuera, valla, campo, mirador, papeles, lago, fachada | fuera o valla, según `salida_cap3` | `_frag/cap4/mover` |
| `lugares` | datamap ubicación → sin_visitar, visitada, con_cheshire, pullita | la de partida, visitada | `_frag/cap4/mover` (y `Inicio`) |
| `aviso` | ninguno, pullita, alcanza, huida, ataque | ninguno | `_frag/cap4/mover`; lo lee `_frag/cap4/llegada` |
| `cheshire` | en_valla, adelante, buscando, acompana, se_fue | en_valla si salió por la puerta y `escalera_cap3` es visitada; si no, adelante | `Valla Rota` (guarda: adelante), `Campo Abierto` (guarda: buscando), enlaces de `Campo Cheshire`; `_frag/cap4/mover` al empezar la cuenta (buscando → se_fue, D4-21) |
| `valla` | sin_encuentro, inicio, llegada | inicio si salió por el patio; si no, sin_encuentro | `Valla Rota` (guarda: llegada) |
| `discusion` | no, si | no | enlace de `Campo Cheshire` |
| `dibujo` | desde_cap3, en_valla, encontrado, dado, negado | desde_cap3 si `dibujo` es si; si no, en_valla | enlace de `Valla Rota` (encontrado); enlaces de `Campo Cheshire` |
| `charlas` | 0-3 | 0 | enlace «Hablar con Cheshire» |
| `lago` | sin_beber, bebido | sin_beber | enlace «Beber» (bebido); `_frag/cap4/mover` al salir del lago (sin_beber) |
| `papeles` | sin_leer, leidos | sin_leer | enlace de cerrar la lectura completa |
| `mirador` | sin_visitar, visitado | sin_visitar | `Mirador` (guarda) |
| `fase` | explorando, cuenta, persecucion | explorando | primer enlace de la fachada que no entra (cuenta); enlace a `Ataque` sola (persecucion) |
| `pasos` | 0-4 | 0 | cada interacción en cuenta (D4-22) |
| `sombra` | no_salio, a_tiempo, ataque_cheshire, persecucion | no_salio | inicio de la cuenta (a_tiempo); enlace a `Ataque` (ataque_cheshire o persecucion) |

- **D4-30 (rol) El ataque del paso 4** lo decide `_frag/cap4/mover` (y los enlaces de beber, charla y cerrar la lectura): si `pasos` llega a 4 y el destino no es la fachada, el enlace va a `Ataque` en vez de a su destino. `c4's lugar` pasa antes al destino: el ataque ocurre al llegar, y la persecución sale desde allí.

### Código de entrada y salida (T-076)
- **D4-31 Entrada:** como el cap. 3 (D-32): `Recapitulación`, `Comprobación del código` y las reacciones comunes. Desde el cap. 4 pueden salir `incompleto` (ficha común nueva, `diseno/comun/codigo-reaccion-incompleto.md`) y `erroneo` con posición: el añadido del cap. 4 `_frag/cap4/codigo/erroneo` dice qué pieza falla con `$codigo's erroneos` y `orden` (la PALABRA, el registro, la cordura o la afinidad; del registro no sabe qué letra, regla del registro 4).
- **D4-32 (rol) Registro del cap. 4** (regla «registrar de más»; lo implanta arquitectura). Actualiza las posiciones de estado y añade hechos al final:

| pos. | dato | clase | valores | de dónde sale |
|---|---|---|---|---|
| 1 | Verdad | estado | 0-6 (al salir del cap. 4, 0-2) | `$estado's verdad` |
| 2 | Cuchillo | estado | nunca, guardado, usado, perdido (no cambia en el cap. 4) | se copia |
| 3 | Dibujo | estado | no, si, **dado**, **negado** (valores nuevos) | `c4's dibujo`: desde_cap3 o encontrado → si; en_valla → no; dado; negado |
| 16 | Cheshire en la valla rota | hecho | sin_encuentro, inicio, llegada | `c4's valla` |
| 17 | Discusión en el campo abierto | hecho | no, si | `c4's discusion` |
| 18 | Charlas con Cheshire | hecho | 0, 1, 2, 3 | `c4's charlas` |
| 19 | Mirador (vio que no hay adónde ir) | hecho | sin_visitar, visitado | `c4's mirador` |
| 20 | La sombra al salir | hecho | no_salio, a_tiempo, ataque_cheshire, persecucion | `c4's sombra` |

- **Lo que no guarda, y por qué:** las pullitas, las visitas y el lago (están en la afinidad o en la cordura); los pasos de la cuenta (solo el resultado, posición 20); si leyó a medias (V-6: el siguiente soporte vuelve a mostrar el mismo fragmento).
- **D4-33 PALABRA del cap. 4** (rol; las palabras las elige el rol, porque al autor le valen las que sean, 2026-12-17): una por combinación de dibujo al salir × si hubo ataque. **No depende de la Verdad**, para que la palabra no deje ver lo que el registro esconde (C5 de P-003, M-11).

| dibujo al salir | sin ataque (no_salio, a_tiempo) | con ataque (ataque_cheshire, persecucion) |
|---|---|---|
| no | ISLAND | CHASE |
| si | POCKET | CLUTCH |
| dado | EMBRACE | CLAWS |
| negado | REFUSAL | ALONE |

- **D4-34 El soporte del código de salida** (autor, 2026-12-17; M-04): `Epílogo` es una habitación oscura donde el silencio solo lo rompe un lápiz rasgando el papel. En medio, un chico con sudadera negra y la capucha puesta (JUS-01; sin nombre, JUS-02), inclinado sobre una hoja; el lápiz se mueve a trazos. De repente se gira, se ajusta la capucha y sale andando deprisa, sin llegar a correr, y deja el dibujo sobre la mesa. **El dibujo es el código:** sus trazos forman el código entero, legible, una sola vez (M-04, como los arañazos del cap. 3, MUJ-07). Samantha no está en la escena. **Dos piezas distintas** (autor, 2026-12-17): `Mansión` es el **final del capítulo**, que acaba con Samantha entrando en la mansión, y el `Epílogo` es la **escena aparte** que da el código. Es el mismo esquema del cap. 3 (`Salida Puerta` o `Salida Patio`, y después el `Epílogo`).

## Decisiones pendientes

Las decide el autor; el diseño no avanza a fichas `preparada` en las zonas afectadas hasta entonces.

- ~~**DUDA-1 Título.**~~ «El exterior» (autor, 2026-12-17).
- ~~**DUDA-2 Soporte del código de salida.**~~ El dibujo del chico (D4-34; autor, 2026-12-17).
- ~~**DUDA-3 Las 8 palabras.**~~ Las elige el rol (D4-33; autor, 2026-12-17).
- ~~**DUDA-4 Decisiones (rol).**~~ Aprobadas todas por el autor (2026-12-17), también D4-25 (la fachada nunca dispara el ataque).
- ~~**DUDA-5 Comentarios del lago por tramo** (D4-16): cuatro frases de Cheshire junto al agua, una por tramo (hostil, recelosa, cómplice, aliada).~~ Las propuso la IA a petición del autor y él las aceptó (T-179, 2026-12-20); están en la ficha `lago-cheshire`.
- ~~**DUDA-6 Campo Abierto → Lago en la persecución.**~~ Acerca (D4-27; autor, 2026-12-17).
- ~~**DUDA-7 (canon, diseno-narrativo)** M-09: añadir el sentido de la empatía a la afinidad (borrador, «Cheshire como guía»).~~ En M-09 (T-178).
- ~~**DUDA-8 (canon, diseno-narrativo)** M-08: el paso «muy grave» (−20), que solo usa el dibujo.~~ En M-08 (T-178); ya no bloquea `Campo Dibujo Negado`.
- ~~**DUDA-9 (canon, diseno-narrativo)** El exterior no está en `bible/`: la isla, el anochecer con niebla, el mirador, el lago (+1 de cordura), la mansión, y que la sombra es la mujer de la planta 3 con su ataque (−1). Hace falta un lugar nuevo en `bible/lugares/` y lo que toque en `mundo.md`.~~ En `bible/lugares/exterior.md` (EXT-01 a EXT-07), M-16 y MUJ-08 (T-178).

## Piezas comunes

No están en `Capitulo 4/fuente/`; las transiciones hacia ellas sí van en «Transiciones».

| pieza | dónde vive | qué hace en el cap. 4 |
|---|---|---|
| `Aviso de contenido` | shared/aviso/ | arranque; «Continuar» va a `Recapitulación` |
| `Comprobación del código` | shared/juego/codigo_reaccion.twee | reacción común (con `incompleto`, T-076, y el añadido `_frag/cap4/codigo/erroneo`); válido: aplica el código y va a `Inicio` |
| `_frag/codigo/comprobar`, `_frag/codigo/aplicar`, `_frag/codigo/generar` | shared/logic/codigo.twee | valida, aplica y genera el código (cap. 4: registro de D4-32) |
| `HUD`, `_frag/cordura/cambiar`, `_frag/afinidad/cambiar` | shared/juego/juego.twee | cordura e inventario; cambios acotados |
| `Game Over` | shared/comun/ | por el desvío, con cordura 0 |
| `_frag/verdad/enlace_abrir`, `pagina`, `navegacion`, `completar`, `reaccion` | shared/logic/verdad.twee | lector de la Verdad en `Papeles` (fragmentos 1 y 2, `_brazos` y `_cheshire`) |

## Pasajes

Abreviaturas: `c4` = `$estado's cap4` (D4-29); `reg` = `$estado's registro`; `inv` = `$estado's inventario`. Etiquetas: `Recapitulación` lleva `inicio-capitulo`, `pedir-codigo` y `no-hud`; `Inicio`, `primera-escena`; `Papeles Lectura` y `Epílogo`, `no-hud`; los `_datos/`, `biblioteca datos`; los `_frag/`, `biblioteca fragmento`. Fichas en `esqueleto` desde el 2026-12-17.

| pasaje | tipo | ficha | lee | escribe | decisiones |
|---|---|---|---|---|---|
| Recapitulación | escena | diseno/cap4/fichas/recapitulacion.md | $codigo | $codigo (en el enlace) | D4-31 |
| _frag/cap4/codigo/erroneo | fragmento | diseno/cap4/fichas/codigo-erroneo.md | $codigo's erroneos, orden | — | D4-31; T-076 |
| Inicio | escena | diseno/cap4/fichas/inicio.md | reg (salida_cap3) | c4 e inv (guarda, con _frag/cap4/estado_inicial); afinidad +5 si empieza en la valla (guarda) | D4-04, D4-06, D4-10 |
| _frag/cap4/estado_inicial | fragmento | diseno/cap4/fichas/estado-inicial.md | reg (salida_cap3, escalera_cap3, dibujo, cuchillo) | c4 (todas las claves), inv | D4-04, D4-05, D4-06, D4-29 |
| _datos/cap4/caminos/fuera | datos | diseno/cap4/fichas/caminos-fuera.md | — | caminos de Fuera de Blackwood | D4-03, D4-07 |
| _datos/cap4/caminos/valla | datos | diseno/cap4/fichas/caminos-valla.md | — | caminos de Valla Rota | D4-03, D4-07 |
| _datos/cap4/caminos/campo | datos | diseno/cap4/fichas/caminos-campo.md | — | caminos de Campo Abierto | D4-03, D4-07 |
| _datos/cap4/caminos/mirador | datos | diseno/cap4/fichas/caminos-mirador.md | — | caminos de Mirador | D4-03, D4-07 |
| _datos/cap4/caminos/papeles | datos | diseno/cap4/fichas/caminos-papeles.md | — | caminos de Papeles | D4-03, D4-07 |
| _datos/cap4/caminos/lago | datos | diseno/cap4/fichas/caminos-lago.md | — | caminos de Lago | D4-03, D4-07 |
| _datos/cap4/caminos/fachada | datos | diseno/cap4/fichas/caminos-fachada.md | — | caminos de Fachada | D4-03, D4-07 |
| _frag/cap4/caminos | fragmento | diseno/cap4/fichas/caminos-menu.md | la tabla que muestra la ubicación; c4 (fase) | en los enlaces, con _frag/cap4/mover | D4-07, D4-09, D4-27 |
| _frag/cap4/mover | fragmento | diseno/cap4/fichas/mover.md | c4 (lugar, lugares, cheshire, fase, pasos, lago) | c4 (lugar, lugares, aviso, pasos, lago, fase, sombra, cheshire), afinidad −5 (pullita, alcanza), cordura −1 (persecución) | D4-08, D4-15, D4-21, D4-22, D4-24, D4-27, D4-30 |
| _frag/cap4/llegada | fragmento | diseno/cap4/fichas/llegada.md | c4 (aviso, pasos, fase, cheshire) | — | D4-08, D4-15, D4-23, D4-24, D4-27 |
| _datos/cap4/pullitas | datos | diseno/cap4/fichas/pullitas.md | — | frases de las pullitas | D4-15 |
| _frag/cap4/pullita | fragmento | diseno/cap4/fichas/pullita.md | _datos/cap4/pullitas | — | D4-15 |
| _frag/cap4/cuenta/1 | fragmento | diseno/cap4/fichas/cuenta-1.md | c4's cheshire | — | D4-23 |
| _frag/cap4/cuenta/2 | fragmento | diseno/cap4/fichas/cuenta-2.md | c4's cheshire | — | D4-23 |
| _frag/cap4/cuenta/3 | fragmento | diseno/cap4/fichas/cuenta-3.md | c4's cheshire | — | D4-23 |
| _frag/cap4/charla | fragmento | diseno/cap4/fichas/charla.md | c4 (cheshire, charlas, lugares, lugar, fase, pasos) | en el enlace: c4 (charlas, pasos), afinidad +5 | D4-14, D4-22 |
| _frag/cap4/charla/1 | fragmento | diseno/cap4/fichas/charla-1.md | — | — | D4-14 |
| _frag/cap4/charla/2 | fragmento | diseno/cap4/fichas/charla-2.md | reg's justin_cap3 | — | D4-14 |
| _frag/cap4/charla/3 | fragmento | diseno/cap4/fichas/charla-3.md | — | — | D4-14 |
| _frag/cap4/persecucion/huida | fragmento | diseno/cap4/fichas/persecucion-huida.md | — | — | D4-27 |
| _frag/cap4/persecucion/ataque | fragmento | diseno/cap4/fichas/persecucion-ataque.md | — | — | D4-27 |
| Fuera de Blackwood | escena | diseno/cap4/fichas/fuera-de-blackwood.md | c4 (lugares, fase) | — | D4-01, D4-03 |
| Valla Rota | escena | diseno/cap4/fichas/valla-rota.md | c4 (cheshire, valla, dibujo, lugares, fase), inv | c4's cheshire, c4's valla, afinidad −5 (guarda); inv y c4's dibujo (en el enlace) | D4-10, D4-11 |
| Valla Dibujo | escena | diseno/cap4/fichas/valla-dibujo.md | — | — | D4-11 |
| Campo Abierto | escena | diseno/cap4/fichas/campo-abierto.md | c4 (cheshire, discusion, dibujo, lugares, fase), inv | c4's cheshire = buscando (guarda) | D4-12, D4-13 |
| Campo Cheshire | escena | diseno/cap4/fichas/campo-cheshire.md | inv (Dibujo), c4's discusion | en los enlaces: c4 (discusion, dibujo, cheshire), inv, afinidad | D4-12, D4-28 |
| Campo Dibujo Dado | escena | diseno/cap4/fichas/campo-dibujo-dado.md | — | — | D4-12; T-040, H-16 |
| Campo Dibujo Negado | escena | diseno/cap4/fichas/campo-dibujo-negado.md | — | — | D4-12, D4-13 |
| Mirador | escena | diseno/cap4/fichas/mirador.md | c4 (mirador, cheshire, papeles, lugares, fase) | c4's mirador (guarda) | D4-03, D4-21 |
| Papeles | escena | diseno/cap4/fichas/papeles.md | $estado's verdad, c4 (papeles, cheshire, fase) | $lectura (lector, en el enlace) | D4-17, D4-18 |
| Papeles Lectura | escena | diseno/cap4/fichas/papeles-lectura.md | $lectura | en el enlace de cerrar: $estado's verdad (lector), c4 (papeles, pasos), afinidad −5 si completa | D4-17, D4-20, D4-22 |
| Papeles Cierre | escena | diseno/cap4/fichas/papeles-cierre.md | $lectura, reg (cuchillo, cuchillo_cap2), c4 (cheshire, pasos) | — | D4-18, D4-19, D4-30 |
| Lago | escena | diseno/cap4/fichas/lago.md | c4 (lago, cheshire, fase, pasos), cordura, afinidad | en el enlace «Beber»: cordura +1, c4 (lago, pasos) | D4-16, D4-22, D4-23 |
| _frag/cap4/lago/cheshire | fragmento | diseno/cap4/fichas/lago-cheshire.md | afinidad (tramo) | — | D4-16 |
| _frag/cap4/lago/reflejo | fragmento | diseno/cap4/fichas/lago-reflejo.md | — | — | D4-23 |
| Fachada | escena | diseno/cap4/fichas/fachada.md | c4 (cheshire, fase, pasos, lugares) | en los enlaces: c4 (fase, sombra) con _frag/cap4/mover | D4-21, D4-24, D4-25 |
| Ataque | escena | diseno/cap4/fichas/ataque.md | c4 (cheshire, lugar) | (el −1 y c4's fase/sombra van en el enlace que lleva aquí) | D4-26, D4-27 |
| Huida Cheshire | escena | diseno/cap4/fichas/huida-cheshire.md | — | — | D4-26 |
| Mansión | escena | diseno/cap4/fichas/mansion.md | c4 (cheshire, sombra) | — | D4-34 |
| Epílogo | escena | diseno/cap4/fichas/epilogo.md | c4 (dibujo, sombra, valla, discusion, charlas, mirador), reg, $estado's verdad | $codigo_final (con _frag/codigo/generar) | D4-31, D4-32, D4-33, D4-34; M-04, JUS-01, JUS-02 |

Ficha común nueva (T-076), fuera del capítulo: `diseno/comun/codigo-reaccion-incompleto.md` (`_frag/codigo/reaccion/incompleto`).

## Grafo

```mermaid
flowchart TD
  rec["Recapitulación"]
  ini["Inicio"]
  fue["Fuera de Blackwood"]
  val["Valla Rota"]
  vdi["Valla Dibujo"]
  cam["Campo Abierto"]
  cch["Campo Cheshire"]
  cdd["Campo Dibujo Dado"]
  cdn["Campo Dibujo Negado"]
  mir["Mirador"]
  pap["Papeles"]
  ple["Papeles Lectura"]
  pci["Papeles Cierre"]
  lag["Lago"]
  fac["Fachada"]
  ata["Ataque"]
  hui["Huida Cheshire"]
  man["Mansión"]
  epi["Epílogo"]
  rec --> ini
  ini --> cam
  ini --> val
  ini --> fue
  fue --> cam
  fue --> val
  val --> cam
  val --> fue
  val --> vdi
  vdi --> cam
  vdi --> fue
  cam --> fue
  cam --> val
  cam --> mir
  cam --> lag
  cam --> cch
  cch --> cdd
  cch --> cdn
  cch --> fue
  cch --> val
  cch --> mir
  cch --> lag
  cdd --> fue
  cdd --> val
  cdd --> mir
  cdd --> lag
  cdn --> fue
  cdn --> val
  cdn --> mir
  cdn --> lag
  mir --> cam
  mir --> fac
  mir --> pap
  pap --> mir
  pap --> ple
  ple --> pci
  pci --> mir
  pci --> ple
  pci --> ata
  lag --> cam
  lag --> fac
  lag --> ata
  fac --> man
  fac --> mir
  fac --> lag
  fue --> ata
  val --> ata
  vdi --> ata
  cam --> ata
  cch --> ata
  cdd --> ata
  cdn --> ata
  mir --> ata
  pap --> ata
  fac --> ata
  ata --> hui
  ata --> fue
  ata --> val
  ata --> cam
  ata --> mir
  ata --> pap
  ata --> lag
  ata --> fac
  hui --> man
  man --> epi
```

## Transiciones

«Caminos» = los enlaces de `_frag/cap4/caminos` con la tabla de la ubicación. «Paso 4» = en la cuenta atrás, la interacción que agota los pasos (D4-30): el enlace va a `Ataque` en vez de a su destino.

| de | a | condición |
|---|---|---|
| Recapitulación | Comprobación del código | enlace de enviar (común) |
| Comprobación del código | Inicio | código válido (común) |
| Inicio | Campo Abierto | caminos de la ubicación de partida |
| Inicio | Valla Rota | caminos, si salió por la puerta |
| Inicio | Fuera de Blackwood | caminos, si salió por el patio |
| Fuera de Blackwood | Campo Abierto | caminos |
| Fuera de Blackwood | Valla Rota | caminos |
| Fuera de Blackwood | Ataque | paso 4 |
| Valla Rota | Campo Abierto | caminos |
| Valla Rota | Fuera de Blackwood | caminos |
| Valla Rota | Valla Dibujo | «Recoger el papel»: dibujo en_valla, Cheshire no está y (no la vio en la valla o ya la vio buscando) (D4-11) |
| Valla Rota | Ataque | paso 4 |
| Valla Dibujo | Campo Abierto | caminos de la valla |
| Valla Dibujo | Fuera de Blackwood | caminos de la valla |
| Valla Dibujo | Ataque | paso 4 |
| Campo Abierto | Fuera de Blackwood | caminos |
| Campo Abierto | Valla Rota | caminos |
| Campo Abierto | Mirador | caminos |
| Campo Abierto | Lago | caminos |
| Campo Abierto | Campo Cheshire | «Acercarse a Cheshire»: cheshire buscando y (lleva el dibujo o no ha discutido) (D4-12) |
| Campo Abierto | Ataque | paso 4 |
| Campo Cheshire | Campo Dibujo Dado | «Darle el dibujo» (con el dibujo) |
| Campo Cheshire | Campo Dibujo Negado | «Negarse» (con el dibujo) |
| Campo Cheshire | Fuera de Blackwood | caminos del campo (tras la discusión, sin el dibujo) |
| Campo Cheshire | Valla Rota | caminos del campo (tras la discusión) |
| Campo Cheshire | Mirador | caminos del campo (tras la discusión) |
| Campo Cheshire | Lago | caminos del campo (tras la discusión) |
| Campo Cheshire | Ataque | paso 4 |
| Campo Dibujo Dado | Fuera de Blackwood | caminos del campo |
| Campo Dibujo Dado | Valla Rota | caminos del campo |
| Campo Dibujo Dado | Mirador | caminos del campo |
| Campo Dibujo Dado | Lago | caminos del campo |
| Campo Dibujo Dado | Ataque | paso 4 |
| Campo Dibujo Negado | Fuera de Blackwood | caminos del campo |
| Campo Dibujo Negado | Valla Rota | caminos del campo |
| Campo Dibujo Negado | Mirador | caminos del campo |
| Campo Dibujo Negado | Lago | caminos del campo |
| Campo Dibujo Negado | Ataque | paso 4 |
| Mirador | Campo Abierto | caminos |
| Mirador | Fachada | caminos |
| Mirador | Papeles | caminos («algo blanco entre los arbustos») |
| Mirador | Ataque | paso 4 |
| Papeles | Mirador | caminos (no cuenta como repetición, D4-15) |
| Papeles | Papeles Lectura | abrir el fragmento (enlace_abrir): queda fragmento y papeles sin_leer (D4-18) |
| Papeles | Ataque | paso 4 |
| Papeles Lectura | Papeles Cierre | cerrar (siempre; gasta el paso en cuenta, D4-22) |
| Papeles Cierre | Mirador | caminos de los papeles |
| Papeles Cierre | Papeles Lectura | volver a abrir, si la lectura fue a medias |
| Papeles Cierre | Ataque | el cierre fue el paso 4 (tras la reacción, D4-22) |
| Lago | Campo Abierto | caminos |
| Lago | Fachada | caminos |
| Lago | Ataque | paso 4 (moverse, beber o charlar) |
| Fachada | Mansión | «Entrar en la mansión» (siempre, también en la cuenta) |
| Fachada | Mirador | caminos (la primera vez empieza la cuenta, D4-21) |
| Fachada | Lago | caminos (la primera vez empieza la cuenta) |
| Fachada | Ataque | paso 4 de una charla en la fachada (llegar nunca dispara el ataque, D4-25) |
| Ataque | Huida Cheshire | con Cheshire |
| Ataque | Fuera de Blackwood | sola: caminos de `c4's lugar` en persecución |
| Ataque | Valla Rota | sola: caminos en persecución |
| Ataque | Campo Abierto | sola: caminos en persecución |
| Ataque | Mirador | sola: caminos en persecución |
| Ataque | Papeles | sola: caminos en persecución |
| Ataque | Lago | sola: caminos en persecución |
| Ataque | Fachada | sola: caminos en persecución |
| Huida Cheshire | Mansión | siempre |
| Mansión | Epílogo | siempre |
| (cualquiera) | Game Over | desvío común con cordura 0 |
