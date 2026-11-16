# Diseño del capítulo 3 — La Huida

> Rol: diseno-capitulos (T-002). Parte del esquema literal del autor, hoy en
> `diseno/cap3/fichas/_esquema-autor.md` (**ubicación provisional**, no es una ficha; su sitio definitivo es
> `diseno/cap3/esquema-autor.md` cuando se cierre T-021).
> El `.twee` de `Capitulo 3/deployment/` es material de partida, no contrato: el autor ha decidido
> rehacer el capítulo casi por completo. Las tablas «Pasajes» y «Transiciones» y el grafo se
> comprobarán con `python3 tools/comprobar_grafo.py 3` cuando el capítulo esté en `fuente/` (T-005).
> **Estado: borrador. Primeras decisiones del autor recogidas (2026-11-08); siguiente paso, el grafo.**

## Objetivo del capítulo

(por completar cuando se cierren las decisiones D-xx)

## Información que debe aparecer

(por completar)

## Decisiones importantes

Decididas por el autor el 2026-11-08, salvo las marcadas «(rol)», que el autor delegó. El id es el de la
decisión pendiente que resuelve.

### Generales
- **G-1 El `.twee` se reescribe por completo** y se recupera de él lo que sea útil. Sus pasajes vacíos son trabajo a medias, no decisiones. *Porqué:* el capítulo quedó a medio hacer.
- **G-2 Donde el esquema y el `.twee` difieren en cordura y en Marta, manda el esquema.**
- **G-3 El esquema no narra.** Que no mencione un detalle del `.twee` (la estatua del hall, el contenido del expediente) no lo descarta. Solo se descarta lo que el esquema contradice.
- **G-4 Inventario: un objeto se conserva salvo que el diseño diga que se pierde.** Dentro del capítulo solo se pierden el cuchillo (segundo intento de defensa contra Marta) y el sándwich (si el deportista lo tira). Todo lo demás se conserva, también la llave tras un encierro (D-11). Al final del capítulo se pierden el sándwich y el acertijo si no se usaron (D-23).

### Estado de entrada
- **D-03 Cordura inicial: 4. Baja solo si Samantha llegó herida del cap. 2** (códigos BLOOD y REJECT), y baja a 3, un nivel (S-1, confirmado).
- **Cheshire espera tras la escalera** si pidió ayuda a Cheshire en el cap. 2: `cheshire` = plan en el eslabón del cap. 2 (hoy, los códigos HELP, OUR-WAY y NO-ESCAPE; mañana, también las palabras nuevas de T-023 con plan). Con `desconocido`, no espera (D-33).
- **KNIFE implica que vio a la mujer.** *Porqué:* en el cap. 2 el cuchillo solo se usa contra ella.

### Código de entrada (T-034)
- **D-32 Reacciones de Cheshire al código** (`docs/CODIGO-ENCADENADO.md` §2 y §5; CHE-08, CHE-06). La escena es la ruptura de la cuarta pared del esquema: Cheshire, en la oscuridad, pide «la clave». Con un código válido sonríe y deja pasar. Con uno que no lo es muestra enfado e irritación y se queda esperando otro. **Después de un error solo se puede reintentar** (autor, 2026-11-10).
  - **Pasajes** (nombres definitivos en las fichas): `Recapitulación` pide el código, con el texto del `.twee` como base, y una reacción por resultado, que elige `Comprobación del código` con `$codigo's resultado` (§5). Las variantes van con `(if:)` dentro de la misma reacción (regla 7).
  - **Resultados posibles en el cap. 3.** El código esperado es un solo eslabón, el del cap. 2:

| `$codigo's resultado` | cuándo, en el cap. 3 | qué tiene que transmitir Cheshire | sale a |
|---|---|---|---|
| `vacio` | no ha escrito nada | impaciencia: no le ha dicho nada; vuelve a pedirlo | reintentar |
| `sobrante` | más de una palabra (p. ej., un código del cap. 4 o un «_» de más) | le trae más de lo que pide: solo quiere **una** palabra, la del final del capítulo anterior. Sin tecnicismos («eslabón», «posición») | reintentar |
| `erroneo` | una palabra que no está en la tabla del cap. 2 | no conoce esa palabra; irritación (base: «Código Erróneo» del `.twee`) | reintentar |
| `incompleto` | **no puede darse** en el cap. 3: una sola palabra esperada, y cero es `vacio` | — | — |
| `valido`, con `sin_estado` falso | una palabra del cap. 2 | sonríe y deja pasar (base: «Código Válido» del `.twee`) | «Comenzar capítulo 3»: `_frag/codigo/aplicar` y luego `Inicio` |
| `valido`, con `sin_estado` cierto | UNKNOWN (D-02) | desconcierto: no consigue leer su camino (base: «Código Desconocido» del `.twee`), pero **la deja pasar** con una sonrisa inquietante. Se quita del `.twee` «vuelve a verme», que impedía continuar | igual que el válido |

  - **Intentos** (autor, 2026-11-16). `$codigo's intentos` cuenta todos los no válidos, también el vacío, y se acumula durante la partida. Las tres reacciones de error (`vacio`, `sobrante` y `erroneo`) suben de tono igual:
    - **Fallo 1:** irritación leve, como el `.twee`.
    - **Fallo 2:** más enfado.
    - **Fallo 3 o más:** sigue enfadada, pero **dice dónde está el código**: la palabra que apareció al final del capítulo anterior. *Porqué:* como solo se puede reintentar, nadie debe quedarse atascado.
    - *Descartados:* dos niveles sin pista y una reacción única.
  - **Lo que no se usa en el cap. 3:** `$codigo's erroneos` y `orden` solo informan cuando hay varios eslabones (cap. 4 y siguientes: el capítulo que falla, la cordura o la afinidad). En el cap. 3 el único eslabón posible es el del cap. 2.
  - **Desde el cap. 4** aparecen `incompleto` (por ejemplo, un código antiguo del cap. 2 solo) y `erroneo` con posición. Cada capítulo lo diseña; si las reacciones deben ser comunes para no copiarlas, lo decide arquitectura (T-044).

### Cordura y Game Over
- **Niveles:** Tranquila 4 (verde), Incómoda 3 (amarillo), Nerviosa 2 (naranja), Pánico 1 (rojo). Nunca pasa de 4. Canon en T-017.
- **Restan cordura (−1):** que Marta atrape a Samantha y la encierre en la 207, y el susto de Cheshire en la escalera. Nada más. *Historia:* el autor dijo primero que solo restaba Marta y luego corrigió: el susto también resta (2026-11-08).
- **Suben la cordura:** los aseos (+1, una sola visita) y el baño de la 207 (+1 en cada visita, S-2 confirmado). El baño de la 207 sirve para recuperarla tras un encierro. Nunca pasa de 4.
- **D-04 Game Over es un pasaje común a todo el juego.** No importa que en el cap. 3 sea difícil de alcanzar. Vive fuera del capítulo: T-022, arquitectura.
- **D-05 Momento del Game Over:** en el pasaje donde la cordura baja de 1 el texto se muestra completo, pero cualquier enlace que elija lleva a `Game Over`.

### Hall y navegación
- **D-06 (rol) Hub único `Hall`.** Inicio (primera vez, Marta) y `Hall` (vueltas) pintan el mismo menú con un bucle sobre una tabla de destinos disponibles (regla 6). Todos los destinos vuelven a `Hall`. *Porqué:* el grafo es una estrella, hay un solo menú que mantener, los eventos del hall (Hartmann, Cheshire) viven en un único sitio y es más fácil de probar. *Descartado:* menú repetido en cada pasaje (malla, como el `.twee`), que ahorra un clic desde la puerta y la recepción, pero multiplica las transiciones.
- **Hartmann sale de la consulta la primera vez que Samantha vuelve a `Hall` desde una sala en la que tuvo que entrar: aseos, cafetería o biblioteca.** Volver desde la puerta principal, la recepción o la escalera no cuenta (S-3 rechazado por el autor). Desbloquea «Ir a la sala de consultas». *En el grafo:* con hub único, los enlaces «Volver al hall» de esas tres salas marcan que se vuelve de una sala, para que `Hall` sepa si toca la escena de Hartmann.
- **D-07 La escalera está disponible desde el principio hasta la primera visita.** Lo único que cambia es si Cheshire está allí haciendo señas, solo en Inicio y con los códigos de ayuda. Si Samantha elige otra cosa, Cheshire ya no estará; la escalera sigue disponible, ahora con el susto.
- **D-08 Al visitar la escalera se habilita el patio y la escalera desaparece del menú:** la opción pasa a ser «Salir al patio».
- **D-09 El final de la escalera es el mismo con o sin Cheshire esperando** (revela el patio y, si lleva el acertijo, se puede preguntar por él). El susto solo ocurre si Cheshire no esperaba.
- **D-10 Se puede preguntar a Cheshire por el acertijo en la escalera y en la 207,** cuando Cheshire abre la puerta, pero **una sola vez**: después de preguntar en un sitio, la opción ya no aparece en el otro (autor, 2026-11-16). En el patio no: no hay vuelta atrás.

### Marta
- **D-11 Si Marta encierra a Samantha, ella conserva la llave** (G-4).
- **D-12 La recepción solo se puede visitar mientras no se tenga la llave.** Marta aparece al salir de la recepción con la llave recién cogida, y solo puede ocurrir una vez.
- **D-13 Segundo intento con el cuchillo:** Marta se lo quita y la encierra en la 207. Manda el esquema sobre el `.twee`.
- **D-14 Sin cuchillo y con el esquive gastado se muestra igualmente «Esquivar a Marta», que falla.**
- **D-28 Por qué Marta no está en la recepción (T-028; N2; HOS-09).** El motivo **no se canoniza**: el texto muestra **que** se va, nunca **adónde** ni **por qué**.
  - **Se va en Inicio:** tras increpar a Samantha, Marta se aleja por uno de los pasillos y desaparece (base: el `.twee`). Como Inicio es siempre lo primero, la recepción está vacía en todas las visitas sin la llave. El mostrador aparece desatendido, y nadie más lo ocupa.
  - **Vuelve por el ruido (autor, 2026-11-16):** abrir la vitrina hace ruido (el cristal, el candado). Al salir de la recepción con la llave, Samantha oye pasos que se acercan, y Marta vuelve a su puesto y la sorprende (D-12). *Porqué:* la vuelta tiene una causa visible y no es una coincidencia (N3). *Descartado:* que vuelva sin más y que haya avisos en visitas anteriores.
  - **Contradicción del `.twee` que no se recupera:** en «Puerta Principal», «las enfermeras en recepción hojeaban papeles». Desde la puerta, la recepción está **vacía**: solo se ve el destello de la llave detrás del mostrador (HOS-09).
- **D-29 Herida reflejada al herir a Marta (M-15, SAM-13).** Cuando Samantha hiere a Marta con el cuchillo, se le abre en el antebrazo derecho una herida **idéntica y fresca** a la que le ha hecho. Nunca se explica (M-07). Con «perdido» (D-13), el segundo intento no hiere a Marta: no hay segunda herida. La cicatriz al leer el expediente sigue D-15 y SAM-14 (V-4).

### Consulta y expediente
- **D-15 (rol; el autor aceptó las dos opciones) Hay cicatriz reciente al leer el expediente si usó el cuchillo en el cap. 2 o si hirió a Marta en el cap. 3.** *Porqué:* la cicatriz que aparece al herir a Marta no puede desaparecer al mirarse los brazos después.
- **D-16 Se mantienen las cicatrices antiguas** del `.twee` (canon en C-11, T-020).
- **D-17 La consulta se cierra tras leer el expediente completo.**
- **D-18 El texto del expediente sigue la versión del `.twee` y de SAM-07** (G-3); el esquema solo lo resumía.
- **D-31 Los tres expedientes de la mesa (T-030; H-09, JUS-06).** Son los de los tres jóvenes que Samantha ve en persona (Valerie, Derek y Justin). Ningún nombre aparece en el cap. 3: el de Derek está tachado (`.twee`), y Justin no se nombra (JUS-02). El del joven con conducta depresiva tiene que parecer **claramente el más incompleto**. *Porqué (spoiler, no se explica nunca en el cap. 3):* Justin no fue paciente de Hartmann; él solo dedujo su perfil por lo que le contaba Samantha (JUS-06). El texto no lo dice ni lo insinúa.
  - **Forma** (rol; la redacción la concreta):
    - **Una sola hoja**, frente a las varias de los otros dos.
    - **Sin los datos que los otros sí tienen:** sin fecha de ingreso, sin registro de sesiones, sin tratamiento y sin firma.
    - **Notas sueltas** a mano, frases sin terminar e interrogantes, en vez de un informe redactado.
    - Samantha puede **notar** que es más pobre que los otros, pero no saca ninguna conclusión.
  - **Contenido:** solo **impresiones**, sin diagnóstico firme: adolescente introvertido, con dificultades para relacionarse y con conducta depresiva (esquema).
  - **Se quita del `.twee` (autor, 2026-11-16):** «Expresión de la autodestrucción mediante ilustraciones…» y «Riesgo elevado de conducta autolesiva». *Porqué:* adelantarían cómo murió (JUS-05) y contradirían que el daño lo aprendió de Samantha.
  - **Dibujos en los márgenes:** figuras de cuerpos caídos (autorretratos, JUS-04; también los «paisajes derruidos» del `.twee`). **Sin calificar el trazo** (autor, 2026-11-16): se quita «trazos torpes». No se insinúa que sean de la misma mano que el dibujo de la cafetería; el lector puede atar cabos, pero el texto no lo empuja. No se dice de quién son.
  - Los expedientes de Valerie y Derek siguen el `.twee` (G-3). Sus tramas son H-09, abierto.
- **D-19 La estatua de Hartmann se mantiene en Inicio** (HAR-05, H-08).

### Verdad en el cap. 3 (T-027)
Canon: M-11 (6 fragmentos en orden y forma fijos; cuentan solo si se leen completos), SAM-14 y P-11.

- **V-1 Soporte de verdad.** El cap. 3 tiene **uno**: el expediente del archivador de la consulta. Muestra el **siguiente fragmento sin leer** (M-11). En el cap. 3 es siempre el **fragmento 1**, porque todo el que entra llega con 0: todas las palabras del cap. 2 llevan `fragmentos` 0, también UNKNOWN. Por eso no hace falta ninguna variante con otro fragmento. Su texto es Página 1-3 (D-18; T-029). Se escribe una sola vez y lo reutilizará el capítulo que vuelva a mostrar el fragmento 1 (T-043).
- **V-2 Qué es «completo».** (rol) Llegar a la última página en una misma lectura. Si cierra antes, se ve «Expediente Incompleto», la consulta sigue abierta y, al volver a abrir el expediente, empieza en la página 1. *Porqué:* «Expediente Completo» sigue inmediatamente a la última página, y así no hay que recordar en qué página se quedó. *Descartado:* acumular páginas entre lecturas, que añade estado y deja «Expediente Completo» sin la lectura que lo provoca.
- **V-3 Qué cuelga de leer completo un fragmento** (vale para el soporte, sea cual sea el fragmento):
  - `$estado's verdad` +1, que da `fragmentos` = 1 en el eslabón (D-25);
  - la consulta se cierra (D-17);
  - Marta aparece en la consulta (segundo encuentro posible, D-25);
  - afinidad −5 (D-26).

  Leer a medias no cambia nada: ni Verdad, ni consulta, ni Marta, ni afinidad.
- **V-4 Qué reacciona al contenido del fragmento 1** (va **con el fragmento 1**, no con «cualquier fragmento completo»):
  - Samantha se mira los brazos buscando una prueba de lo que acaba de leer (el corte de los 8 años);
  - cicatriz reciente (D-15) y cicatrices antiguas (SAM-14) si usó el cuchillo en el cap. 2 o hirió a Marta en el cap. 3. Si no, piel limpia y la duda «¿Estaba el doctor mintiendo?».

  Si un capítulo posterior muestra el fragmento 1 a quien no lo leyó aquí, esta reacción va con él (anotado en T-038).
- **V-5 Sin adelantos.** Ningún texto del cap. 3 fuera de Página 1-3 puede adelantar SAM-07, HAR-07 ni MAR-06 (M-11). Zonas que vigilar en sus fichas:
  - el archivador antes de abrirlo;
  - «Expediente Incompleto», que no resume páginas no leídas;
  - la herida del antebrazo en los aseos (M-15), que no puede apuntar al corte de la infancia;
  - las frases de Marta, que no pueden dejar ver que conoce a Samantha desde niña (MAR-06).
- **V-6 Recuperar el fragmento si se salta.** Dentro del cap. 3 no hay límite: la consulta solo se cierra tras leerlo completo, así que se puede reintentar hasta salir del capítulo. Si sale sin leerlo, el primer soporte del cap. 4 muestra el fragmento 1 (M-11). Asegurar que hay soportes de sobra a partir del cap. 4 es T-038, que tiene que contar con que se llega al cap. 4 con 0 o con 1 fragmento.

### Salas
- **D-30 Espejo de los aseos (T-028; HOS-07).** Es un espejo **normal**: no está rajado, empañado de forma rara ni deformado, y no muestra ninguna anomalía. Solo refleja lo que diga la ficha: el arañazo de la cara si llegó herida del cap. 2, y su cara cansada. *Porqué:* es el tercer espejo de la obra, y repetir el recurso del espejo roto (H-05) lo acercaría a «el espejo que dice la verdad». **No se recupera del `.twee`:** «Aseos - Herida» lo pinta «rajado en una esquina».
- **D-20 Cafetería:** revisitable siempre; «Acercarse a la mesa» (y coger la hoja) y «Hacer cola» siguen disponibles hasta hacerlas. Las visitas siguientes tienen texto corto.
- **D-21 Biblioteca:** revisitable siempre; «Explorar los pasillos» está disponible hasta obtener el acertijo. Después, solo la descripción y la recepcionista mirando mal a Samantha.
- **D-22 El dibujo no tiene uso en el cap. 3; es para el futuro,** así que su posesión tiene que llegar al cap. 4 (D-25).
- **D-24 La habitación 207 tras el encierro es un mini-hub** (cama, escritorio, baño con +1 de cordura) antes de que Cheshire abra la puerta.

### Afinidad con Cheshire
Añadido del autor al esquema (2026-11-08). Canon pendiente en T-024 (C-16).
- **D-27 Es un dato oculto.** El lector nunca sabe cuánta afinidad tiene: no sale en el HUD. Se nota en cómo trata Cheshire a Samantha (más hostil o más amigable) en capítulos futuros, y como dato es clave para llegar a un final concreto de la historia.
- **Regla:** sube al hacer caso a Cheshire; baja al llevarle la contraria, discutir con ella o no aceptar su ayuda.
- **D-26 Qué la mueve en el cap. 3.** Pasos de M-08: ++ = +10, + = +5, − = −5, −− = −10, 0 sin efecto. Revisada con el autor el 2026-11-16 (T-025).

| dónde | decisión | afinidad | valor | porqué (autor) |
|---|---|---|---|---|
| Inicio | acercarse a Cheshire cuando hace señas tras la escalera | ++ | +10 | le hace caso nada más verla |
| Inicio | elegir otro destino | 0 | 0 | no es rechazarla |
| Escalera o 207 (D-10) | preguntarle por el acertijo (una sola vez) | + | +5 | pedirle ayuda está bien, pero el acertijo indica que Samantha investiga por su cuenta, no lo que Cheshire quiere |
| 207 tras el encierro | ignorar a Cheshire | −− | −10 | Cheshire llama, se va y deja la puerta abierta: no hay diálogo ni reproche |
| 207 tras el encierro | acercarse a la puerta | ++ | +10 | |
| 207 tras el encierro, si se acercó a la puerta | Cheshire le reprocha que no fuera al patio que ya le enseñó (solo si la escalera ya reveló el patio) | −− | −10 | automático: es la consecuencia de no haberle hecho caso antes. Se suma al ++ de acercarse (neto 0) |
| Marta, primer uso del cuchillo | defenderse con el cuchillo (hiere a Marta) | ++ | +10 | CHE-13 |
| Marta, segundo uso del cuchillo | defenderse otra vez (falla: lo pierde y acaba en la 207, D-13) | ++ | +10 | CHE-13 premia el acto de defenderse, no el resultado |
| Patio | ayudar al deportista (de cualquier forma; acaba en reproche) | −− | −10 | ayudar a otros es lo que Cheshire le reprocha |
| Patio | ir directa con Cheshire | ++ | +10 | |
| Salida | por el patio, por donde indicó Cheshire | ++ | +10 | |
| Salida | por la puerta principal | −− | −10 | |
| Consulta | leer el expediente completo | − | −5 | Samantha se da cuenta de que Cheshire no le cuenta todo |

**Decisiones de T-025 (autor, 2026-11-16):**
1. **Reproche en la 207 (N6):** se mantiene **automático** (−−). No es una elección, sino el coste de una decisión anterior: haber visto el patio y no haber ido. Ocurre **solo si Samantha se acerca a la puerta**, porque forma parte del diálogo; si la ignora, Cheshire no se asoma. *Descartado:* narrarlo sin que sume (el autor quiere que pese) y convertirlo en una decisión nueva.
2. **207, acercarse + reproche:** sí se suman, con un neto de 0. Con el patio ya revelado, acercarse vale 0 e ignorar −10; sin el patio revelado, acercarse +10 (Cheshire se burla, pero no reprocha) e ignorar −10.
3. **Segundo intento con el cuchillo:** también ++. *Descartado:* +, 0 o −.
4. **Deportista (−−) frente a ir directa (++):** la diferencia de 20 puntos es **intencionada**. El patio es la última decisión antes de salir.
5. **Defenderse con el cuchillo ++:** confirmado por el canon (CHE-13; P-10 resuelto).
- **El acertijo suma +5 donde se pregunte** (escalera o 207), y solo se puede preguntar una vez (D-10; autor, 2026-11-16).

**Rango del cap. 3 con esta tabla** (antes de acotar a 0-100):
- **Máximo, +50.** Se acerca a Cheshire en Inicio (+10) y le pregunta por el acertijo en la escalera o en la 207 (+5, una sola vez). Hiere a Marta con el cuchillo (+10) y lee el expediente completo (−5), que hace falta para el segundo encuentro. En ese segundo encuentro vuelve a usar el cuchillo (+10), lo pierde y acaba en la 207. Se acerca a la puerta (+10, con reproche −10). En el patio va directa con Cheshire (+10) y sale por el patio (+10). Otro orden (pasar antes por la 207, sin reproche, y después por la escalera) da también +50.
- **Mínimo, −25.** Lee el expediente completo (−5). Agota el esquive y la encierran. Ignora a Cheshire en la 207 (−10). Sale por la puerta principal (−10).
- Con la entrada del cap. 2 (35-65, M-08), el cap. 3 termina entre 10 y 100, y se acota con `(max:)`.
- **Distinto de M-08**, cuyo *porqué* dice «entre −45 y +55»: pendiente para diseno-narrativo (T-042). No cambia ninguna regla ni ningún valor de paso.

## Decisiones pendientes

- **D-01 (decidida; pasada al código encadenado en T-027).** El cap. 3 lee su código de entrada con el mecanismo común de `shared/logic` (`_frag/codigo/comprobar` y `_frag/codigo/aplicar`, `docs/CODIGO-ENCADENADO.md` §5; hecho en T-026). Para empezar el cap. 3, el código es **una sola palabra**: el eslabón del cap. 2 (`bible/decisiones.md`). Del cap. 2 al 3 no viajan cordura ni afinidad: el cap. 3 las calcula al empezar (D-03; M-08).
  - **Qué lee el cap. 3 del eslabón:** `encuentro`, `herida`, `cuchillo`, `cheshire` y `fragmentos` (siempre 0), de `_datos/codigo/cap2`. Las 20 palabras antiguas valen, con los supuestos de la tabla «Estado que llega del cap. 2». Las palabras nuevas por combinación completa llegan con T-023, T-032 y T-035, en la misma tabla y junto a las antiguas.
  - **Qué cambia en el capítulo:** solo los pasajes de la clave. «Comprobación Código Capítulo 2» y «Configuración Variables Finales» del `.twee` se sustituyen por el contrato de §5 (T-005). El resto del diseño lee `$estado` y `$estado's heredado's cap2`, nunca el texto del código.
  - **Salida:** D-25.
- **D-02 (decidida; T-027).** UNKNOWN es un **código antiguo válido sin estado**: todas sus dimensiones son `desconocido`, la afinidad empieza en 50 y la cordura en 4, con `$codigo's sin_estado` a `true` (`docs/CODIGO-ENCADENADO.md` §6). Ningún código nuevo genera UNKNOWN, porque la tabla del cap. 2 cubrirá todas las combinaciones. Reacción de Cheshire: D-32; qué ve el cap. 3 con cada dimensión `desconocido`: D-33 (en D-25).
- **D-23 (decidida):** el sándwich solo sirve para el deportista. No se puede comer.
- **D-25 (decidida, T-037):** el código de salida al cap. 4 sigue el contrato de `bible/decisiones.md` (T-033). Detalle, combinaciones alcanzables y casos `desconocido` en «D-25 Código de salida al cap. 4», más abajo.

### D-25 Código de salida al cap. 4 (T-037)

**Contrato** (`bible/decisiones.md`, «Eslabón del cap. 3», canon desde T-033). El código que enseña el epílogo es `P2_P3_C_A` (M-04, `docs/CODIGO-ENCADENADO.md` §1):
- **P2:** la palabra con la que se entró al cap. 3, tal cual.
- **P3, palabra del cap. 3:** una por combinación de tres dimensiones, con su estado **al terminar** el capítulo:

| dimensión | valores | cuándo vale cada uno en el cap. 3 |
|---|---|---|
| fragmentos | 0, 1 | 1 si leyó el expediente **completo** (fragmento 1, M-11; D-17). Leerlo a medias da 0 |
| cuchillo | nunca, guardado, usado, perdido | **nunca:** no lo tenía al empezar (el cap. 3 no da ningún cuchillo). **guardado:** lo tiene y no lo ha usado contra Marta. **usado:** hirió a Marta una vez (M-15: herida reflejada) y lo conserva. **perdido:** hirió a Marta y en el segundo intento Marta se lo quitó (D-13) |
| dibujo | si, no | si cogió la hoja de la mesa de la cafetería (JUS-01, D-22). No se pierde en el capítulo (G-4) |

- **C** (cordura final, 1-4) y **A** (palabra del tramo de afinidad) van **fuera** de P3, como eslabones de estado.

**Qué se quita de la versión anterior de D-25 y porqué:**
- **«salida» (puerta o patio):** no entra en P3. *Porqué:* ya cuenta en la afinidad (D-26: patio ++, puerta −−), que viaja en A; duplicarla doblaría las palabras sin que ningún capítulo la lea. Si un capítulo futuro la necesita, se añade con `desconocido` para las palabras anteriores (`bible/decisiones.md`).
- **«cordura final» y «afinidad» dentro de la palabra:** viajan en C y A, que cada capítulo sustituye (opción A de `docs/CODIGO-ENCADENADO.md` §4). Meterlas en P3 multiplicaría la tabla por 16 (opción D, descartada).
- **El cuchillo con 3 valores (lo tiene, lo perdió, nunca lo tuvo):** pasa a 4. *Porqué:* herir a Marta deja una herida permanente en el antebrazo de Samantha (M-15, SAM-13), y «lo tiene» no distingue si la hirió. «perdido» ya implica la herida.
- **«Usará el mecanismo de D-01» (una palabra por frontera) y «depende de T-018»:** superado. Desde T-018 y T-026 el código es una cadena (M-04) y la palabra del cap. 3 lleva solo las decisiones de este capítulo.
- Siguen sin cruzar el sándwich, el acertijo y la llave (D-23, M-12), y tampoco la mujer, los encierros, el susto, los aseos, el deportista ni Cheshire en la 207 o en el patio (`bible/decisiones.md`, «No entran»).

#### Combinaciones alcanzables

**Fuente.** El `.twee` de `Capitulo 3/deployment/` **no basta** para decidirlo: `Recepcion`, `Cafeteria`, `Biblioteca` y `Patio` están vacíos; no hay llave ni epílogo (el capítulo no termina); Marta solo aparece desde `Cerrar`, tras el expediente completo, y `$marta_herida` y `$atrapada` nunca pasan a `true`. Con ese grafo solo se llegaría a 5 combinaciones y ninguna termina. El recuento se hace contra las **decisiones del diseño** (G-1: el `.twee` se reescribe), que son las que mandan:
- Marta solo aparece en **dos** momentos: al salir de la recepción con la llave recién cogida (D-12, una sola vez) y al cerrar el expediente leído completo (esquema; D-17 cierra la consulta, así que también una sola vez). El esquema no tiene ningún otro encuentro.
- El primer uso del cuchillo hiere a Marta; el segundo lo pierde (D-13). Esquivar funciona una vez; el segundo esquive falla y acaba en la 207 (D-14), sin tocar el cuchillo.
- La recepción (con la llave), la consulta (tras volver de aseos, cafetería o biblioteca) y la cafetería se pueden visitar en cualquier orden antes de salir. Solo el patio corta el capítulo (no hay vuelta atrás); la puerta principal con la llave, también.

**Respuesta a la pregunta de T-037:** sí. «perdido» exige **dos** encuentros con Marta con el cuchillo en la mano, y el único segundo encuentro posible es el del expediente completo (o el de la recepción, si el primero fue el del expediente). Por tanto **«perdido» exige `fragmentos` = 1** (y, además, haber cogido la llave, que no es dimensión).

| # | fragmentos | cuchillo | dibujo | alcanzable | camino o motivo |
|---|---|---|---|---|---|
| 1 | 0 | nunca | no | sí | Llega sin cuchillo (cap. 2: sin_ofrecer, rechazado o entregado); no termina el expediente; no coge la hoja |
| 2 | 0 | nunca | si | sí | Como 1, y coge la hoja en la cafetería |
| 3 | 0 | guardado | no | sí | Llega con cuchillo (aceptado o utilizado); sale por el patio sin la llave, o esquiva a Marta en la recepción; no termina el expediente |
| 4 | 0 | guardado | si | sí | Como 3, y coge la hoja |
| 5 | 0 | usado | no | sí | Llega con cuchillo; hiere a Marta al salir de la recepción (D-12); no termina el expediente |
| 6 | 0 | usado | si | sí | Como 5, y coge la hoja |
| 7 | 0 | perdido | no | **no** | Sin expediente completo solo hay un encuentro con Marta (D-12), y perderlo exige el segundo uso (D-13) |
| 8 | 0 | perdido | si | **no** | Mismo motivo que 7 |
| 9 | 1 | nunca | no | sí | Llega sin cuchillo; lee el expediente completo; ante Marta esquiva o la atrapa (D-14) |
| 10 | 1 | nunca | si | sí | Como 9, y coge la hoja |
| 11 | 1 | guardado | no | sí | Llega con cuchillo; lee el expediente completo; en cada encuentro esquiva o se deja atrapar, nunca usa el cuchillo |
| 12 | 1 | guardado | si | sí | Como 11, y coge la hoja |
| 13 | 1 | usado | no | sí | Llega con cuchillo; hiere a Marta en uno de los encuentros (recepción o expediente) y no lo vuelve a usar |
| 14 | 1 | usado | si | sí | Como 13, y coge la hoja |
| 15 | 1 | perdido | no | sí | Llega con cuchillo; coge la llave y lee el expediente completo; hiere a Marta en el primer encuentro y vuelve a sacarlo en el segundo, en cualquier orden |
| 16 | 1 | perdido | si | sí | Como 15, y coge la hoja |

**Total: 14 combinaciones alcanzables** (16 nominales menos 2). Es el número de palabras del cap. 3 que pide T-032 y el número de filas de `_datos/codigo/cap3` que ajusta T-036.

*Condiciones de las que depende el recuento* (si el diseño cambia alguna, hay que recontar): solo dos encuentros con Marta (D-12, D-17); el cap. 3 no da ningún cuchillo nuevo; el dibujo no se pierde (G-4); la cafetería sigue disponible hasta el final (D-20). Cuando el capítulo esté en `fuente/` (T-005), los recorridos deben confirmar las 14 (T-041).

#### Puntos del cap. 3 que leen el cap. 2: caso `desconocido`

Un código antiguo puede no transmitir una dimensión (`desconocido`, `_datos/codigo/cap2`; `docs/CODIGO-ENCADENADO.md` §6). Regla del contrato (`bible/decisiones.md`, lectura 5): no se inventan decisiones que el jugador no tomó. **D-33 (autor, 2026-11-16, T-034): en el cap. 3, `desconocido` se lee siempre como «no ocurrió»**, también el uso del cuchillo en HOPE. No cambia el número de combinaciones: cada caso acaba en uno de los valores ya contados.

| punto del cap. 3 | dimensión del cap. 2 | códigos con `desconocido` | qué ve el cap. 3 |
|---|---|---|---|
| Afinidad inicial (M-08) | cuchillo, cheshire | cuchillo: UNKNOWN. cheshire: SCARE, BLOOD, REJECT, FEAR, NOTHING, HIDDEN, GRATEFUL, KNIFE, HOPE, UNKNOWN | cuenta 0 (contrato) |
| Cordura inicial (D-03) | herida | UNKNOWN | cordura 4 (contrato) |
| Inventario inicial (M-12) | cuchillo | UNKNOWN | **sin cuchillo**: su eslabón del cap. 3 lleva el cuchillo como «nunca». Solo empiezan con cuchillo `aceptado` y `utilizado`; HOPE (`entregado`) no lo tiene |
| Inicio: Cheshire espera tras la escalera; diálogo del plan fallido (D-07, D-09) | cheshire (plan) | los diez de la fila de afinidad | **sin plan**: Cheshire no espera; en la escalera, el susto |
| Aseos: arañazo en la cara | herida | UNKNOWN | **sin herida**: no hay arañazo |
| Aseos: herida en el antebrazo y sangre en el filo | cuchillo (utilizado) | UNKNOWN; HOPE (`entregado` no dice si lo usó antes) | **no lo usó**: ni herida ni sangre |
| Expediente: cicatriz reciente y antiguas (D-15, SAM-14) | cuchillo (utilizado) | UNKNOWN; HOPE | **no lo usó**: piel limpia, salvo que hiera a Marta en el cap. 3. Coincide con los aseos (D-15) |
| Escalera sin Cheshire: recuerdo de la mujer o inquietud | encuentro | HOPE, UNKNOWN | **no la vio**: inquietud ante la oscuridad |
| Salida por la puerta: figura en la escalera | encuentro | HOPE, UNKNOWN | **no la vio**: sin figura |
| Salida por el patio: figura en la ventana | encuentro | HOPE, UNKNOWN | **no la vio**: sin figura |
| Código de entrada: reacción a UNKNOWN | todas (`sin_estado`) | UNKNOWN | D-32 |

*Para la implementación:* el capítulo compara cada dimensión con su valor positivo (`is "si"`, `is "plan"`, `is in (a:"aceptado","utilizado")`, `is "utilizado"`), nunca con el negativo. Así, `desconocido` cae solo en «no ocurrió». *Descartado:* una variante neutra propia para «no se sabe», que añade textos sin decisiones detrás.

### Propuesta para D-01 (y D-02, D-25), aprobada por el autor el 2026-11-08: una palabra por recorrido, sacada de una tabla común
> **Superada en parte (T-037).** Desde T-018 y T-026 el código es una cadena (M-04): esta propuesta sigue valiendo para el **primer eslabón** (frontera 2→3). Para la salida al cap. 4 manda «D-25 Código de salida al cap. 4» y `bible/decisiones.md`.

**Problema.** El código del cap. 2 es una palabra elegida por una cadena de condiciones con prioridad. Solo transmite la primera dimensión que encaja. El cap. 3 reconstruye el estado con otra tabla escrita a mano, y las dos pueden desalinearse (el caso de KNIFE).

**Propuesta.**
1. **El código sigue siendo una sola palabra** (M-04 y «una palabra similar» del esquema), pero cada palabra corresponde a **una combinación completa** de las dimensiones que cruzan, no a la primera condición que se cumple.
2. **Hay una única tabla de datos por frontera** (cap. 2→3, cap. 3→4) en `shared/logic`: palabra → datamap con todas las dimensiones (p. ej. `mujer`, `herida`, `cuchillo`, `cheshire`). El capítulo que termina busca la palabra de su estado. El que empieza lee el estado de la palabra. Es la misma tabla en los dos lados, así que no pueden desalinearse.
3. **Las palabras antiguas del cap. 2 siguen valiendo:** entran en la tabla con los supuestos de la tabla «Estado que llega del cap. 2». Nadie que ya tenga un código se queda fuera.
4. **No hay palabra «desconocida»:** el capítulo que termina siempre encuentra su fila, porque la tabla cubre todas las combinaciones posibles. UNKNOWN deja de existir para los códigos nuevos y queda como código antiguo válido sin estado (D-02).
5. **Cuántas palabras:** las combinaciones alcanzables, que se cuentan con el grafo del cap. 2 (unas pocas decenas). Si son demasiadas, se reducen las dimensiones que cruzan, no la tabla.
6. **Las palabras las elige el autor** (tienen que «leerse» como resumen del recorrido, como HOPE o KNIFE).

*Consecuencias:* el grafo del cap. 3 no cambia; solo cambia el pasaje de la clave, que lee la tabla. Cambian el `Final` del cap. 2 (implementacion, capítulo publicado; hay que regrabar los recorridos) y `shared/logic` (arquitectura). Alternativas descartadas por ahora: un código compuesto (dos palabras o sufijos), que se lee peor y contradice «una palabra similar», y guardar el estado en el navegador entre capítulos, que no funciona si se cambia de dispositivo y es una decisión de arquitectura.

## Estado que llega del cap. 2

Deducido de `Capitulo 2/fuente/final.twee`, que elige la primera condición que se cumple. Datos
del cap. 2: `ataque_planta_3` es haber visto a la mujer; «utilizado» y `herida` solo ocurren tras
verla, y son excluyentes (con cuchillo lo usa, sin él la hiere). `?` = el código no lo transmite.

| código | mujer vista | herida en la cara | cuchillo | Cheshire en planta 1 |
|---|---|---|---|---|
| SPEED | no | no | sin_ofrecer | no la vio |
| IGNORE | no | no | sin_ofrecer | ignorada |
| ANGRY | no | no | sin_ofrecer | enfadada |
| HELP | no | no | sin_ofrecer | ayuda (plan de distracción) |
| SCARE | sí | no | sin_ofrecer | ? |
| BLOOD | sí | sí | sin_ofrecer | ? |
| REJECT | sí | sí | rechazado | ? |
| FEAR | sí | no | rechazado | ? |
| MY-WAY | no | no | rechazado | ignorada |
| MAD | no | no | rechazado | enfadada |
| OUR-WAY | no | no | rechazado | ayuda |
| NOTHING | no | no | rechazado | sin elección |
| HIDDEN | sí | no | aceptado | ? |
| CHANGE | no | no | aceptado o entregado ? | ignorada |
| CRAZY | no | no | aceptado o entregado ? | enfadada |
| NO-ESCAPE | no | no | aceptado o entregado ? | ayuda |
| GRATEFUL | no | no | aceptado | sin elección |
| KNIFE | sí | no | utilizado | ? |
| HOPE | ? | no | entregado (¿usado antes? ?) | ? |
| UNKNOWN | — | — | — | — |

Diferencias con la tabla del `.twee` («Configuración Variables Finales»): KNIFE no marca la mujer como vista, aunque usar el cuchillo implica haberla visto; la ayuda de Cheshire solo se marca con HELP, no con OUR-WAY ni NO-ESCAPE; HOPE se da por «usado».

## Conflictos con el canon

Una entrada por concepto. Estado: `pendiente de canonizar` / `canonizado` / `descartado (adaptado al canon)`.
Las zonas afectadas quedan como **DUDA** en el diseño y en sus fichas.

| id | concepto | origen | choca con / falta | tarea | zonas y fichas afectadas (DUDA) | estado |
|---|---|---|---|---|---|---|
| C-01 | Cafetería y biblioteca en la planta 1, con su gente (cola, cajera, gente sin rostro; recepcionista, lectores) | esquema (y enlaces vacíos del `.twee`) | HOS-06 sigue en [PROPUESTO]; HOS-01 no las lista | T-016 | Cafetería, Cafetería Mesa, Cafetería Cola, Biblioteca, Biblioteca Pasillos | pendiente de canonizar |
| C-02 | Aseos de la planta 1; puerta tras la escalera al patio; vitrina con candado de 4 cifras y llave «Puerta Principal» en recepción; arbustos y valla rota del patio | esquema (aseos y puerta del patio también en el `.twee`) | HOS-01 y HOS-04 no los incluyen | T-016 | Aseos, Escaleras, Recepción, Candado, Patio | pendiente de canonizar |
| C-03 | Cordura: Tranquila 4 (verde), Incómoda 3 (amarillo), Nerviosa 2 (naranja), Pánico 1 (rojo); tope 4; por debajo de 1, Game Over, pasaje común a todo el juego; restan el encierro de Marta y el susto de la escalera, suman los aseos y el baño de la 207 | esquema y decisiones del autor (2026-11-08) | M-05 [PROPUESTO] usa otros nombres (Normal, Nerviosa, Ansiosa, Pánico) y deja el 0 sin decidir | T-017 | HUD (fragmento), todos los pasajes que restan cordura, Game Over | pendiente de canonizar |
| C-04 | Escena de Game Over: Samantha con camisa de fuerza en un rincón de su habitación, tics; Hartmann tras la mirilla: «Lo siento, Sam…» | esquema | No existe en el canon; revisar C5: insinúa SAM-10 y MUJ-05 (la Samantha «actual» encerrada) | T-017 | Game Over | pendiente de canonizar |
| C-05 | Inventario y sus objetos: cuchillo, dibujo, sándwich, acertijo, llave | esquema | No está en `mundo.md` ni en `decisiones.md`; `contexto-minimo.md` solo cita cordura y HUD | T-018 | HUD, Aseos, Cafetería Mesa, Cafetería Cola, Biblioteca Pasillos, Recepción, Marta, Escaleras, Patio | pendiente de canonizar |
| C-06 | «Verdad»: hito al leer el expediente completo, que influye en el final de la historia | esquema | Mecánica nueva, sin canon (M-xx) | T-018 | Expediente, Expediente Cerrar, Epílogo (código) | pendiente de canonizar |
| C-07 | Acertijo de la biblioteca y combinación 0812 | esquema | Sin canon; ¿0812 significa algo en la historia (p. ej., los 8 años de SAM-07)? | T-018 | Biblioteca Pasillos, Escaleras, Candado | pendiente de canonizar |
| C-08 | Chico de la sudadera negra (dibuja a Cheshire con rasgos felinos; paga el sándwich; Samantha se sonroja), chica pelirroja del vestido, chico deportista: los tres expedientes de H-09 en persona | esquema | Personajes nuevos sin ficha; H-09 sin pago decidido; posible relación con CHE-09 y H-13 (spoiler) | T-019 | Cafetería, Cafetería Mesa, Cafetería Cola, Biblioteca Pasillos, Patio y sus ramas | pendiente de canonizar |
| C-09 | Figurantes con papel: cajera, recepcionista de la biblioteca, enfermeros del patio | esquema | Sin canon; el estilo prohíbe añadir personas que no estén en la ficha | T-019 | Cafetería Cola, Biblioteca, Patio | pendiente de canonizar |
| C-10 | Samantha: siempre le gustó leer (Alicia, Los tres mosqueteros, Jekyll y Hyde, Drácula); se sonroja con el chico; no lleva dinero | esquema | Pasado de Samantha no canonizado; Alicia enlaza con CHE-04 y CHE-09 | T-020 | Biblioteca, Biblioteca Pasillos, Cafetería, Cafetería Cola | pendiente de canonizar |
| C-11 | Heridas reflejadas: herir a la mujer (cap. 2) o a Marta (cap. 3) abre la misma herida o cicatriz en el antebrazo de Samantha; cicatrices antiguas (`.twee`) | esquema y `.twee` | H-12 abierto, sin pago; N8 (autolesión) | T-020 | Aseos, Marta Defensa, Expediente Cerrar | pendiente de canonizar |
| C-12 | Revelación al lector del expediente de Samantha (SAM-07, HAR-07, MAR-06). La versión del texto ya no es conflicto: sigue la del `.twee` y SAM-07 (D-18) | `.twee` | SAM-07, HAR-07 y MAR-06 son SPOILER-NO-REVELAR pero su fuente es este expediente | T-020 | Archivador, Expediente (páginas) | pendiente de canonizar |
| C-15 | Contrato de estado entre capítulos (entrada del cap. 2; salida al cap. 4) | esquema y `.twee` | `bible/decisiones.md` estaba en [PROPUESTO]; canonizado en T-033 y aplicado en D-25 (T-037). Quedan abiertas las reacciones a `desconocido` (T-034) | T-018, T-033 | Clave (entrada), Epílogo (código) | canonizado |
| C-16 | Afinidad con Cheshire: mecánica nueva que sube al hacerle caso y baja al llevarle la contraria, discutir o rechazar su ayuda; clave para el final; se cuenta desde el cap. 2 (cuchillo aceptado o rechazado, plan de distracción aceptado o arrepentimiento) | añadido del autor al esquema (2026-11-08) | Sin canon; relación con CHE-10 y M-06 (spoiler: Cheshire es el mecanismo de defensa) | T-024 | Inicio/Hall, Escalera, 207 Cheshire, Marta, Patio y sus ramas, salidas, Epílogo (código) | pendiente de canonizar |

(C-13 y C-14 se reservaron para la estatua y las cicatrices antiguas; se tratan como decisiones D-19 y D-16, y solo pasan a conflicto si la decisión exige cambiar el canon.)

## Diferencias con el `.twee` actual

(se completa al cerrar el grafo; el análisis inicial está en la conversación del 2026-11-08 y se resume en las decisiones D-xx)

## Pasajes

(por diseñar)

## Grafo

(por diseñar)

## Transiciones

(por diseñar)

## Progreso

- **Hecho:**
  - Rama `capitulo-3`, subida.
  - Esquema literal del autor (ubicación provisional, ver más abajo).
  - Análisis inicial.
  - Tabla de estado que llega del cap. 2.
  - Registro de conflictos (C-01…C-12, C-15; tareas T-016…T-020).
  - Decisiones del autor: G-1…G-4, D-01…D-24 salvo D-25, y S-1 y S-2. S-3 rechazado: Hartmann solo aparece al volver de aseos, cafetería o biblioteca.
  - Tareas de arquitectura T-021, T-022 y T-023 (esta, aprobada).
  - Afinidad con Cheshire: el añadido del autor está al final del esquema; conflicto C-16 y tarea T-024; D-26 (qué la mueve en el cap. 3) y D-27 (oculta) decididas por el autor.
- **Falta:** objetivo, información que debe aparecer, pasajes, grafo, transiciones, diferencias con el `.twee` y esqueletos de ficha.
- **D-25 decidida (T-037):** eslabón del cap. 3 al contrato de `bible/decisiones.md`; 14 combinaciones alcanzables; casos `desconocido` anotados para T-034.
- **T-034:** D-32 (reacciones de Cheshire al código, con tres niveles según los intentos) y D-33 (`desconocido` = «no ocurrió»).
- **T-030:** D-31 (los tres expedientes; el de Justin, el más incompleto, sin la línea de autolesión ni «trazos torpes»).
- **T-028:** D-28 (Marta fuera de la recepción y vuelta por el ruido), D-29 (herida reflejada) y D-30 (espejo normal).
- **T-027:** D-01 y D-02 pasadas al código encadenado; Verdad en el cap. 3 (V-1…V-6).
- **D-26 revisada (T-025):** valores de M-08 en la tabla; reproche de la 207 automático, solo si se acerca a la puerta; segundo uso del cuchillo ++; salto del deportista intencionado. Rango del cap. 3: de −25 a +50.
- **Decisiones pendientes:** ninguna de afinidad (calibrada en T-024 y T-025).
- **Conflictos abiertos:** todos, pendientes de canonizar (T-016…T-020 y T-024).
- **Ubicación provisional del esquema:** `diseno/cap3/fichas/_esquema-autor.md` **no es una ficha**. Está ahí porque las comprobaciones aún no admiten `diseno/cap3/esquema-autor.md` (T-021). Cuando arquitectura cierre T-021: `git mv diseno/cap3/fichas/_esquema-autor.md diseno/cap3/esquema-autor.md`, quitar el aviso de su cabecera y actualizar las referencias (cabecera de este fichero, T-002, T-016 y T-021 en `pendientes.md`).
- **Por dónde seguir:**
  1. Dibujar el grafo completo con hub único: clave → Inicio/Hall → puerta, recepción y candado, aseos, cafetería, biblioteca, escalera, consulta y expediente, Marta, 207 mini-hub, patio, epílogo y Game Over. Las zonas que dependen de T-016…T-020 quedan marcadas DUDA.
  2. El autor revisa el grafo.
  3. Esqueletos de ficha.
