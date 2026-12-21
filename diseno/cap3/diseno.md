# Diseño del capítulo 3 — La Huida

> Rol: diseno-capitulos (T-002). Parte del esquema literal del autor, `diseno/cap3/esquema-autor.md` (no es una ficha).
> El `.twee` de `Capitulo 3/deployment/` es material de partida, no contrato: el autor ha decidido
> rehacer el capítulo casi por completo. Las tablas «Pasajes» y «Transiciones» y el grafo se
> comprobarán con `python3 tools/comprobar_grafo.py 3` cuando el capítulo esté en `fuente/` (T-005).
> **Estado: diseño cerrado (T-002). Grafo, tablas y D-34…D-46 aprobados por el autor el 2026-11-27; 50 fichas en `esqueleto` en `diseno/cap3/fichas/`. Puesto al día el 2026-12-09 con las decisiones del autor de T-060 (T-079…T-089): 51 pasajes y fichas (`_frag/cap3/207/insiste`, T-088).**

## Objetivo del capítulo

Samantha sale de la sesión con Hartmann y, por primera vez, consigue salir del hospital: por la puerta principal, con la llave de la recepción, o por el patio que le enseña Cheshire. Por el camino descubre que la planta 1, vacía en los capítulos anteriores, está llena de gente cuyo rostro no consigue ver, y se cruza con tres jóvenes que la afectan sin saber por qué. Si lee su expediente, recibe la primera pieza de su pasado (fragmento 1 de la Verdad) y su propio cuerpo la contradice o le da la razón. Desde este capítulo cuentan la cordura, el inventario y la afinidad con Cheshire.

## Información que debe aparecer

- **Cheshire pide la clave**, rompiendo la cuarta pared, y reacciona al código: `Recapitulación` y lo común (D-32, T-054).
- **Cordura e inventario a la vista** (HUD, M-05 y M-12) en todos los pasajes salvo los `no-hud`. La afinidad **nunca** se ve (D-27).
- **Marta increpa a Samantha y se va por un pasillo** (D-28); la **estatua de Hartmann** (D-19, HAR-05); si Cheshire espera, **Cheshire tras la escalera haciendo señas**: `Inicio`.
- **Hartmann sale de la consulta** la primera vez que Samantha vuelve de aseos, cafetería o biblioteca: `_frag/cap3/hall/hartmann`.
- **La puerta principal está cerrada** y, al otro lado de la recepción **vacía**, se ve un destello (HOS-09, D-28): `Puerta Principal`.
- **Vitrina con candado de 4 cifras y la llave «Puerta Principal»** (HOS-09, M-13): `Recepción`, `Candado`, `Vitrina Abierta`. **Marta vuelve por el ruido** al salir con la llave: `Recepción Marta`.
- **El espejo de los aseos es normal** (HOS-07, D-30). Samantha solo ve sus propias marcas: las que llegan del cap. 2 (arañazo, herida del antebrazo, sangre del filo) y, si hirió a Marta antes de entrar, la herida reflejada y la sangre del filo (T-083): `Aseos`.
- **Cafetería y biblioteca llenas de gente sin rostro** (HOS-06, M-14), con sus figurantes (cajera, recepcionista): `Cafetería`, `Biblioteca`.
- **El chico de la sudadera** (JUS-01, sin nombre: JUS-02): el sonrojo, la mesa vacía, el **dibujo de Cheshire con rasgos felinos**, el sándwich que paga y el «¿quién eres?»: `Cafetería`, `Cafetería Mesa`, `Cafetería Dibujo`, `Cafetería Cola`. Samantha **no lleva dinero** (SAM-12).
- **A Samantha siempre le gustó leer**, con sus cuatro libros (SAM-12, SAM-03): `Biblioteca Pasillos`.
- **La pelirroja** (VAL-01, sin nombre: VAL-04) y el **acertijo** con el texto de M-13: `Biblioteca Pasillos`.
- **Cheshire revela la puerta del patio** tras la escalera (HOS-08): `_frag/cap3/escalera/patio`. Pista y chiste sobre el acertijo (D-10): `_frag/cap3/cheshire/acertijo`.
- **Los tres expedientes de la mesa**, el de Justin el más incompleto (D-31, H-09): `Consulta Escritorio`.
- **El fragmento 1 de la Verdad** (SAM-07, HAR-07, MAR-06) **solo dentro del expediente** (V-5): páginas comunes (T-049); la reacción de los brazos (V-4, SAM-14): `_frag/verdad/1/reaccion`.
- **Herida reflejada al herir a Marta** (M-15, SAM-13, D-29): `Marta Defensa`.
- **Patio**: pacientes cabizbajos, enfermeros, el deportista (DER-01, sin nombre: DER-03), Cheshire en los arbustos y la **valla rota** (HOS-04): `Patio`, `Patio Deportista`, `Patio Sándwich`, `Patio Levantarse`, `Patio Cheshire`.
- **La mujer de la planta 3**, si Samantha la vio en el cap. 2: en la escalera al salir por la puerta (`Salida Puerta`), en una ventana de la planta 3 al salir por el patio (`Salida Patio`) y arañando la pared en el `Epílogo`: sus arañazos son el **código de salida** entero (D-25; cómo: C-17, M-04 y MUJ-07).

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
- **Cheshire espera tras la escalera** si pidió ayuda a Cheshire en el cap. 2: `cheshire` = plan en el eslabón del cap. 2 (HELP, OUR-WAY y NO-ESCAPE; T-023 confirmó que no hay palabras nuevas). Con `desconocido` (solo UNKNOWN), no espera (D-33).
- **Usar el cuchillo en el cap. 2 implica haber visto a la mujer** (KNIFE y HOPE). *Porqué:* en el cap. 2 el cuchillo solo se usa contra ella, y «entregado» solo sale de «utilizado» (T-047).

### Código de entrada (T-034)
- **D-32 Reacciones de Cheshire al código** (`docs/CODIGO-ENCADENADO.md` §2 y §5; CHE-08, CHE-06). La escena es la ruptura de la cuarta pared del esquema: Cheshire, en la oscuridad, pide «la clave». Con un código válido sonríe y deja pasar. Con uno que no lo es muestra enfado e irritación y se queda esperando otro. **Después de un error solo se puede reintentar** (autor, 2026-11-10).
  - **Pasajes:** `Recapitulación` pide el código, con el texto del `.twee` como base; al reintentar muestra una variante de segunda petición, con «Nuevo código» del `.twee` como base (T-054, DUDA-10 a). Una reacción por resultado, **común a todos los capítulos** (T-044, `docs/CODIGO-ENCADENADO.md` §5 bis; fichas `diseno/comun/codigo-reaccion-<r>.md`, T-054), que elige `Comprobación del código` con `$codigo's resultado`. Las variantes van con `(if:)` dentro de la misma reacción (regla 7).
  - **Resultados posibles en el cap. 3.** El código esperado es un solo eslabón, el del cap. 2:

| `$codigo's resultado` | cuándo, en el cap. 3 | qué tiene que transmitir Cheshire | sale a |
|---|---|---|---|
| `vacio` | no ha escrito nada | impaciencia: no le ha dicho nada; vuelve a pedirlo | reintentar |
| `sobrante` | más de una palabra (p. ej., un código del cap. 4 o un «_» de más) | le trae más de lo que pide: solo quiere lo que apareció al final del capítulo anterior, ni más ni menos. **Sin contar palabras**, porque la reacción es común y desde el cap. 4 el código tiene varias (autor, T-054, DUDA-3 a). Sin tecnicismos («eslabón», «posición») | reintentar |
| `erroneo` | una palabra que no está en la tabla del cap. 2 | no conoce esa palabra; irritación (base: «Código Erróneo» del `.twee`) | reintentar |
| `incompleto` | **no puede darse** en el cap. 3: una sola palabra esperada, y cero es `vacio` | — | — |
| `valido`, con `sin_estado` falso | una palabra del cap. 2 | sonríe y deja pasar (base: «Código Válido» del `.twee`) | «Comenzar capítulo 3»: `_frag/codigo/aplicar` y luego `Inicio` |
| `valido`, con `sin_estado` cierto | UNKNOWN (D-02) | desconcierto: no consigue leer su camino (base: «Código Desconocido» del `.twee`), pero **la deja pasar** con una sonrisa inquietante. Se quita del `.twee` «vuelve a verme», que impedía continuar | igual que el válido |

  - **Intentos** (autor, 2026-11-16). `$codigo's intentos` cuenta todos los no válidos, también el vacío, y se acumula durante la partida. Las tres reacciones de error (`vacio`, `sobrante` y `erroneo`) suben de tono igual:
    - **Fallo 1:** irritación leve, como el `.twee`.
    - **Fallo 2:** más enfado.
    - **Fallo 3 o más:** sigue enfadada, pero **dice dónde está el código**: lo que apareció escrito al final del capítulo anterior, tal cual, sin nombrar dónde apareció ni quién lo dio (vale también cuando el código tiene varias palabras; autor, T-054). *Porqué:* como solo se puede reintentar, nadie debe quedarse atascado.
    - Cada reacción tiene sus tres textos y da la pista a su manera: nueve textos, sin niveles ni pista compartidos (autor, T-054, DUDA-1 a y DUDA-2 a). `valido` y `desconocido` no cambian con los fallos previos (DUDA-6 a).
    - *Descartados:* dos niveles sin pista y una reacción única.
  - **Lo que no se usa en el cap. 3:** `$codigo's erroneos` y `orden` solo informan cuando el código tiene varias piezas (cap. 4 y siguientes: la PALABRA, el registro, la cordura o la afinidad; P-003). En el cap. 3 el único eslabón posible es el del cap. 2.
  - **Desde el cap. 4** aparecen `incompleto` (por ejemplo, un código antiguo del cap. 2 solo) y `erroneo` con posición. Las reacciones son comunes (T-044, opción C); lo propio de un capítulo va en su añadido `_frag/capN/codigo/<r>`. La ficha de `incompleto` y el añadido del cap. 4 por posición van con el diseño del cap. 4 (T-076).
  - **Lo que no pasa a la reacción común** (T-054): el papel que sostiene Cheshire en el `.twee` (es el del cap. 2; el código del cap. 3 son arañazos) y «la habitación» (es de `Recapitulación`).

### Cordura y Game Over
- **Niveles:** Tranquila 4 (verde), Incómoda 3 (amarillo), Nerviosa 2 (naranja), Pánico 1 (rojo). Nunca pasa de 4. Canon: M-05 (T-017).
- **Restan cordura (−1):** que Marta atrape a Samantha y la encierre en la 207, y el susto de Cheshire en la escalera. Nada más. *Historia:* el autor dijo primero que solo restaba Marta y luego corrigió: el susto también resta (2026-11-08).
- **Suben la cordura:** los aseos (+1, una sola visita) y el baño de la 207 (+1 en cada visita, S-2 confirmado). El baño de la 207 sirve para recuperarla tras un encierro. Nunca pasa de 4.
- **D-04 Game Over es un pasaje común a todo el juego.** No importa que en el cap. 3 sea difícil de alcanzar. Vive fuera del capítulo: T-022, arquitectura.
- **D-05 Momento del Game Over:** en el pasaje donde la cordura baja de 1 el texto se muestra completo, pero cualquier enlace que elija lleva a `Game Over`.

### Hall y navegación
- **D-06 (rol) Hub único `Hall`.** Inicio (primera vez, Marta) y `Hall` (vueltas) pintan el mismo menú con un bucle sobre una tabla de destinos disponibles (regla 6). Todos los destinos vuelven a `Hall`. *Porqué:* el grafo es una estrella, hay un solo menú que mantener, los eventos del hall (Hartmann, Cheshire) viven en un único sitio y es más fácil de probar. *Descartado:* menú repetido en cada pasaje (malla, como el `.twee`), que ahorra un clic desde la puerta y la recepción, pero multiplica las transiciones.
- **Hartmann sale de la consulta la primera vez que Samantha vuelve a `Hall` desde una sala en la que tuvo que entrar: aseos, cafetería o biblioteca.** Volver desde la puerta principal, la recepción o la escalera no cuenta (S-3 rechazado por el autor). Desbloquea «Entrar en la sala de consultas». *En el grafo:* con hub único, los enlaces «Volver al hall» de esas tres salas y de sus subescenas marcan que se vuelve de una sala, para que `Hall` sepa si toca la escena de Hartmann.
- **D-07 La escalera está disponible desde el principio hasta la primera visita.** Lo único que cambia es si Cheshire está allí haciendo señas, solo en Inicio y con los códigos de ayuda. Si Samantha elige otra cosa, Cheshire ya no estará; la escalera sigue disponible, ahora con el susto.
- **D-08 Al visitar la escalera se habilita el patio y la escalera desaparece del menú:** la opción pasa a ser «Salir al patio».
- **D-09 El final de la escalera es el mismo con o sin Cheshire esperando** (revela el patio y, si lleva el acertijo y aún no ha abierto la vitrina, se puede preguntar por él, D-10). El susto solo ocurre si Cheshire no esperaba.
- **D-10 Se puede preguntar a Cheshire por el acertijo solo en la escalera,** una vez, si Samantha lleva el acertijo y **todavía no tiene la llave** (no ha abierto la vitrina) (autor, 2026-12-16, T-153). *Porqué:* a la 207 solo se llega en el segundo encuentro con Marta, y uno de los dos es siempre `Recepción Marta`, que viene de `Vitrina Abierta`: en la 207 el acertijo ya está resuelto, y preguntar por él no tiene sentido; lo mismo en la escalera si ya abrió la vitrina. La condición es el inventario (`Llave`), sin estado nuevo. *Antes (autor, 2026-11-16):* también en la 207, una sola vez entre los dos sitios. En el patio no: no hay vuelta atrás.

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
  - `$estado's verdad` +1, que da Verdad 1 en la posición 1 del registro y `fragmentos` = 1 en la PALABRA (D-25);
  - la consulta se cierra (D-17);
  - Marta aparece en la consulta (segundo encuentro posible, D-25);
  - afinidad −5 (D-26).

  Leer a medias no cambia nada: ni Verdad, ni consulta, ni Marta, ni afinidad.
- **V-4 Qué reacciona al contenido del fragmento 1** (va **con el fragmento 1**, no con «cualquier fragmento completo»):
  - Samantha se mira los brazos buscando una prueba de lo que acaba de leer (el corte de los 8 años);
  - cicatriz reciente (D-15) y cicatrices antiguas (SAM-14) si usó el cuchillo en el cap. 2 o hirió a Marta en el cap. 3. Si no, piel limpia y la duda «¿Estaba el doctor mintiendo?».

  Si un capítulo posterior muestra el fragmento 1 a quien no lo leyó aquí, esta reacción va con él (anotado en T-038).

  *Fichas (T-049, 2026-12-02):* `diseno/verdad/fragmento-1-pagina-1…3.md` y `fragmento-1-reaccion.md`. Decidido por el autor: la reacción no lee claves de ningún capítulo; quien la muestra define antes la temporal `_brazos` (`"marcados"` o `"limpios"`), y en el cap. 3 lo hace «Expediente Completo» con la condición de arriba (contrato: T-069). Una sola marca fresca aunque se cumplan las dos condiciones. El contenedor y la cabecera «Página P» van en cada página. La frase de mirarse los brazos pasa de «Expediente Completo» a la reacción.
- **V-5 Sin adelantos.** Ningún texto del cap. 3 fuera de Página 1-3 puede adelantar SAM-07, HAR-07 ni MAR-06 (M-11). Zonas que vigilar en sus fichas:
  - el archivador antes de abrirlo;
  - «Expediente Incompleto», que no resume páginas no leídas;
  - la herida del antebrazo en los aseos (M-15), que no puede apuntar al corte de la infancia;
  - las frases de Marta, que no pueden dejar ver que conoce a Samantha desde niña (MAR-06).
- **V-6 Recuperar el fragmento si se salta.** Dentro del cap. 3 no hay límite: la consulta solo se cierra tras leerlo completo, así que se puede reintentar hasta salir del capítulo. Si sale sin leerlo, el primer soporte del cap. 4 muestra el fragmento 1 (M-11). Asegurar que hay soportes de sobra a partir del cap. 4 es T-038, que tiene que contar con que se llega al cap. 4 con 0 o con 1 fragmento.

### Salas
- **D-30 Espejo de los aseos (T-028; HOS-07).** Es un espejo **normal**: no está rajado, empañado de forma rara ni deformado, y no muestra ninguna anomalía. Solo refleja lo que diga la ficha: el arañazo de la cara si llegó herida del cap. 2, y su cara cansada. *Porqué:* es el tercer espejo de la obra, y repetir el recurso del espejo roto (H-05) lo acercaría a «el espejo que dice la verdad». **No se recupera del `.twee`:** «Aseos - Herida» lo pinta «rajado en una esquina».
  - **Qué ve Samantha** (autor, 2026-12-03, T-060, DUDA de `aseos` opción b; T-083). Los aseos reaccionan al cap. 2 **y a haber herido a Marta antes de entrar**:
    - **arañazo** en la cara si `h2's herida` es si;
    - **herida del antebrazo** si el cuchillo del cap. 2 es `utilizado` o `entregado`;
    - **herida reflejada de Marta** si `c3's cuchillo` es usado o perdido (D-29). Sabe cuándo apareció, pero no cómo. Si también tiene la del cap. 2, se ven las dos;
    - **sangre en el filo** si lleva el cuchillo manchado: `c3's cuchillo` usado, o guardado con el del cap. 2 `utilizado`;
    - **reflexión** si no se da ninguna de las anteriores (también con UNKNOWN, D-33).
  - *Porqué:* como en D-15, la herida que se abre al herir a Marta no puede pasar desapercibida al lavarse. Ningún texto la explica (M-07) ni apunta al corte de la infancia (V-5).
- **D-20 Cafetería:** revisitable siempre; «Acercarse a la mesa» (y coger la hoja) y «Hacer cola» siguen disponibles hasta hacerlas. Las visitas siguientes tienen texto corto.
  - **Las subescenas no vuelven a su sala** (autor, 2026-12-03 y 2026-12-05, T-060; T-084). Ofrecen las otras acciones que queden y «Volver al hall». *Porqué:* volver a la sala repetiría su texto de entrada, así que el texto de las visitas siguientes solo se ve al entrar de nuevo desde el hall.
    - `Cafetería Mesa`: coger la hoja (`Cafetería Dibujo`), ir a la barra (`Cafetería Cola`, mientras `cola` sea pendiente) y volver al hall.
    - `Cafetería Dibujo`: ir a la barra (mientras `cola` sea pendiente) y volver al hall.
    - `Cafetería Cola`: acercarse a la mesa (`Cafetería Mesa`, mientras no tenga el Dibujo) y volver al hall.
    - `Biblioteca Pasillos`: solo volver al hall (D-21).
    - `Consulta Escritorio`: revisar el archivador y volver al hall.
    - `Consulta Archivador` y `Expediente Incompleto`: leer el expediente, revisar el escritorio y volver al hall (D-44).
    - «Volver al hall» va a `Hall`. En la cafetería y la biblioteca marca la vuelta de sala (D-06, D-36); en la consulta no, porque `consulta` ya es abierta.
- **D-21 Biblioteca:** revisitable siempre; «Explorar los pasillos» está disponible hasta obtener el acertijo. Después, solo la descripción y la recepcionista mirando mal a Samantha. Las subescenas no vuelven a la sala: `Biblioteca Pasillos` sale solo al hall (D-20).
- **D-47 El acertijo se lee sobre un papel, dentro de `Biblioteca Pasillos`** (autor, 2026-12-15, T-138). Los seis versos de M-13 van en un recuadro con aspecto de nota de papel, del mismo estilo que los documentos (el diario del cap. 2, el expediente: `.pagina-libro`), pero pequeño, como el «pequeño trozo de papel» que recoge Samantha. Va entre «Hay unas líneas escritas a mano:» y «Samantha lo lee una vez», sin pasaje ni enlace nuevos y sin cambiar una palabra (M-13). El pasaje conserva el HUD. *Porqué:* la escena no se corta justo cuando Samantha lo lee dos veces y el grafo no cambia. Los versos se quedan escritos en el pasaje, no en un fragmento: solo salen aquí (`_frag/cap3/cheshire/acertijo` no los repite) y así `comprobar_pasaje.py` sigue comparándolos con la ficha. *Descartado:* un pasaje `Acertijo` con «Leer el papel», como `Libro` y `Expediente` (un clic más y la escena partida). *Web:* `web/game.json` solo trata como documento pasajes enteros; el autor avisa a Jorge de que el papel va dentro del pasaje.
- **D-48 Las citas de los expedientes del escritorio se leen sobre papel** (autor, 2026-12-15). En `Consulta Escritorio`, las cinco citas de los tres expedientes van en la misma nota de papel que el acertijo (D-47: `.pagina-libro nota-papel`) en lugar de en `<blockquote>`. Sin pasaje ni enlace nuevos y sin cambiar una palabra. *Porqué:* son documentos que Samantha lee, como el acertijo, el diario y el expediente.
- **D-22 El dibujo no tiene uso en el cap. 3; es para el futuro,** así que su posesión tiene que llegar al cap. 4 (D-25).
- **D-24 La habitación 207 tras el encierro** se explora antes de que Cheshire abra la puerta: cama, escritorio y baño (con +1 de cordura). Ya no es un mini-hub: `Habitación 207` solo se ve una vez y las subescenas enlazan entre sí (D-40; autor, 2026-12-05, T-060; T-088).

### Afinidad con Cheshire
Añadido del autor al esquema (2026-11-08). Canon: M-08 y M-09 (T-024; C-16 canonizado).
- **D-27 Es un dato oculto.** El lector nunca sabe cuánta afinidad tiene: no sale en el HUD. Se nota en cómo trata Cheshire a Samantha (más hostil o más amigable) en capítulos futuros, y como dato es clave para llegar a un final concreto de la historia.
- **Regla:** sube al hacer caso a Cheshire; baja al llevarle la contraria, discutir con ella o no aceptar su ayuda.
- **D-26 Qué la mueve en el cap. 3.** Pasos de M-08: ++ = +10, + = +5, − = −5, −− = −10, 0 sin efecto. Revisada con el autor el 2026-11-16 (T-025).

| dónde | decisión | afinidad | valor | porqué (autor) |
|---|---|---|---|---|
| Inicio | acercarse a Cheshire cuando hace señas tras la escalera | ++ | +10 | le hace caso nada más verla |
| Inicio | elegir otro destino | 0 | 0 | no es rechazarla |
| Escalera (D-10) | preguntarle por el acertijo (una sola vez, antes de abrir la vitrina) | + | +5 | pedirle ayuda está bien, pero el acertijo indica que Samantha investiga por su cuenta, no lo que Cheshire quiere |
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
- **El acertijo suma +5** al preguntar en la escalera, una sola vez y antes de abrir la vitrina (D-10; autor, 2026-11-16 y 2026-12-16).

**Rango del cap. 3 con esta tabla** (antes de acotar a 0-100):
- **Máximo, +50.** Se acerca a Cheshire en Inicio (+10) y le pregunta por el acertijo en la escalera, antes de abrir la vitrina (+5). Hiere a Marta con el cuchillo (+10) y lee el expediente completo (−5), que hace falta para el segundo encuentro. En ese segundo encuentro vuelve a usar el cuchillo (+10), lo pierde y acaba en la 207. Se acerca a la puerta (+10, con reproche −10). En el patio va directa con Cheshire (+10) y sale por el patio (+10). Otro orden (pasar antes por la 207, sin reproche, y después por la escalera) da +45: llega a la escalera con la llave y ya no puede preguntar por el acertijo (D-10, T-153).
- **Mínimo, −25.** Lee el expediente completo (−5). Agota el esquive y la encierran. Ignora a Cheshire en la 207 (−10). Sale por la puerta principal (−10).
- Con la entrada del cap. 2 (35-65, M-08), el cap. 3 termina entre 10 y 100, y se acota con `(max:)`.
- Este rango solo está aquí: M-08 explica el valor de los pasos sin cifras, y el rango de cada capítulo vive en su diseño (T-042, T-063).
- **El rango es asimétrico, y es intencionado** (decidido por el autor, 2026-12-02, T-064). Desde 35, hostil (≤ 25) se alcanza con −10 o menos; desde 50, solo con el recorrido mínimo exacto (−25); desde 65, nunca. Aliada (≥ 75) se alcanza con +40 desde 35, +25 desde 50 y +10 desde 65. *Porqué:* el umbral que decide el final es aliada; hostil frente a recelosa solo cambia algún diálogo y el trato de Cheshire (M-09: sin la Verdad, cualquier tramo que no sea aliada lleva al final de afinidad baja; con la Verdad, recelosa y cómplice también). El tramo viaja entre capítulos (M-08), así que quien no le hace caso puede llegar a hostil más adelante. El cap. 3 premia más acercarse a Cheshire que rechazarla. No cambia ningún valor de paso.

### Estructura del grafo (rol; aprobadas por el autor el 2026-11-27)
Lo que el esquema y las decisiones del autor no fijaban y el grafo necesita. Las propuso el rol y **el autor las aprobó con el grafo el 2026-11-27**, sin cambios.

- **D-34 Estado del capítulo en `$estado's cap3`** (regla 5: enums, no booleanos sueltos). Lo crea `_frag/cap3/estado_inicial` (D-45). *Porqué:* una clave por cada cosa que el grafo tiene que recordar, y `cuchillo` es ya el valor de P3 (D-25), así el epílogo no reconstruye nada. *Descartado:* las más de 30 variables sueltas del `.twee`.

| clave | valores | al empezar | la cambian |
|---|---|---|---|
| `cheshire_hall` | esperando, se_fue, no | esperando si `h2's cheshire` es `plan` (D-07, D-33); si no, no | el menú del hall: se_fue al elegir algo que no es la escalera |
| `escalera` | sin_visitar, visitada | sin_visitar | `Escalera` (guarda) |
| `consulta` | oculta, hartmann_sale, abierta, cerrada | oculta | «Volver al hall» de aseos, cafetería y biblioteca y de sus subescenas (hartmann_sale); `Hall` (abierta, guarda); cerrar el expediente completo (cerrada, V-3) |
| `puerta` | sin_visitar, visitada | sin_visitar | `Puerta Principal` (guarda) |
| `recepcion` | sin_visitar, visitada | sin_visitar | `Recepción` (guarda) |
| `aseos` | sin_visitar, visitados | sin_visitar | `Aseos` (guarda) |
| `cafeteria` | sin_visitar, visitada | sin_visitar | `Cafetería` (guarda) |
| `cola` | pendiente, hecha | pendiente | `Cafetería Cola` (guarda) |
| `biblioteca` | sin_visitar, visitada | sin_visitar | `Biblioteca` (guarda) |
| `acertijo` | sin_encontrar, encontrado, preguntado | sin_encontrar | `Biblioteca Pasillos` (guarda); preguntar a Cheshire en la escalera (enlace, D-10) |
| `esquive` | disponible, gastado | disponible | opciones de Marta (enlace) |
| `cuchillo` | nunca, guardado, usado, perdido | guardado si `h2's cuchillo` es `aceptado` o `utilizado`; si no, nunca | opciones de Marta (enlace, D-13) |
| `habitacion_207` | sin_explorar, explorada | sin_explorar | todos los enlaces de cama, escritorio y baño (D-40) |
| `deportista` | sin_ayudar, levantado, sandwich | sin_ayudar | `Patio Deportista` (enlaces) |
| `salida` | dentro, puerta, patio | dentro | el enlace que lleva al `Epílogo` desde `Salida Puerta` (puerta) o `Salida Patio` (patio), el mismo que mueve la afinidad (D-26). Solo la lee el `Epílogo` (registro, posición 8; T-157) |
| `expedientes` | sin_leer, leidos | sin_leer | `Consulta Escritorio` (guarda de primera vez: leidos). Solo la lee el `Epílogo` (registro, posición 12; T-157) |
| `cheshire_207` | sin_ver, vista | sin_ver | «Volver al hall» de `207 Cheshire` y de `207 Ignorar` (enlace): vista. La lee el susto de la escalera (D-42; T-085) |

  - **Inventario** (`$estado's inventario`, M-12): «Cuchillo» (al empezar, si `cuchillo` es guardado), «Dibujo», «Sándwich», «Acertijo» y «Llave», en el orden en que se recogen. Son los nombres de M-12; la ficha de `_frag/cap3/estado_inicial` puede afinar cómo se ven. `cuchillo` y «Cuchillo» cambian siempre en el mismo enlace.
  - **`cheshire_207`** (autor, 2026-12-09; T-085). Tiene dos valores y no tres: la línea de la escalera es la misma si Samantha se acercó a la puerta o la ignoró, porque en los dos casos Cheshire le abre la puerta. *Descartado:* `sin_ver`, `puerta`, `ignorada`, que añade un valor que nadie lee (si un capítulo futuro lo necesita, se añade entonces). Se escribe en el enlace de volver al hall: la 207 solo se ve una vez (C-03: el primer encuentro con Marta nunca acaba en la 207), así que equivale a una guarda de primera vez y queda en «Transiciones». No cruza al cap. 4 (D-25).
  - **D-23 al final:** el sándwich y el acertijo no cruzan, y el inventario tampoco viaja en el código (M-12), así que el epílogo no tiene que quitarlos.
- **D-35 Un solo menú del hall,** `_frag/cap3/hall/menu`, que muestran `Inicio` y `Hall`. Pinta con un bucle los destinos disponibles de `_datos/cap3/destinos`, que solo guarda el texto y el pasaje de cada uno (regla 6). La disponibilidad es la de la tabla «Transiciones». Su enlace hace lo que depende del destino: con Cheshire esperando, la escalera suma +10 (D-26) y cualquier otro destino la hace irse (D-07). *Porqué:* D-06 pide un solo menú; si viviera en `Hall`, `Inicio` tendría que copiarlo (regla 7).
- **D-36 Dónde va cada cambio de estado** (regla 4):
  - **Con guarda de primera vez, en la sala** que solo se visita una vez o cuyo suceso solo ocurre una vez: el +1 de los aseos, el susto (−1) y la marca de la escalera, los objetos de la cola y de los pasillos, las primeras visitas.
  - **En el enlace que toma la decisión:** la cordura del encierro y la afinidad del cuchillo, en las opciones de Marta, para que la escena de la captura se vea ya con la cordura nueva (D-05); el +1 del baño de la 207 (S-2, en cada visita); la afinidad de la puerta de la 207, del patio y del acertijo; el dibujo, la llave y el sándwich que se entregan.
  - **V-3** (consulta cerrada y afinidad −5), en el enlace que cierra un expediente leído completo, junto con `_frag/verdad/completar`.
  - **La afinidad de la salida** (D-26), en el enlace que lleva al `Epílogo` desde `Salida Puerta` (−10) o `Salida Patio` (+10).
  - **La vuelta de sala** (D-06, S-3), en el enlace «Volver al hall» de aseos, cafetería y biblioteca y de sus subescenas: si `consulta` es oculta, pasa a hartmann_sale.
  - **La afinidad cambia con un fragmento común,** `_frag/afinidad/cambiar`, igual que la cordura con `_frag/cordura/cambiar`: suma `_delta` y acota de 0 a 100 (M-08). Está en `shared/juego/juego.twee` (T-057). *Porqué:* sin él, cada uno de los once pasajes que la mueven (tabla «Transiciones»; eran nueve antes de T-088, que reparte la puerta de la 207 entre cama, escritorio y baño) repetiría el acotado.
- **D-37 Puerta principal con la llave:** el mismo destino del menú lleva a `Salida Puerta` en vez de a `Puerta Principal` (esquema: «utilizará la llave directamente»). Sin la llave, `Puerta Principal`: la primera vez, el destello y se desbloquea la recepción; después, el suspiro.
- **D-38 Recepción y candado:** `Candado` pide las cuatro cifras. Si acierta, `Vitrina Abierta` (coge la llave y lee la etiqueta), cuyo único enlace, salir de la recepción, lleva a `Recepción Marta` (D-12, D-28). Si falla, `Candado Fallido` (suelta el candado), que deja reintentar o volver a la recepción. Un campo vacío cuenta como combinación no válida y también va a `Candado Fallido`. Desde `Candado` también se vuelve a la recepción sin probar ninguna combinación, con «Soltar el candado» (autor, 2026-12-02, T-060; T-079). *Porqué:* Marta aparece siempre al salir con la llave recién cogida, y no hace falta recordar si es «recién». Sin «Soltar el candado», quien no tiene el acertijo solo podría salir fallando a propósito.
- **D-39 Marta: un fragmento de opciones,** `_frag/cap3/marta/opciones`, que muestran `Recepción Marta` y `Expediente Completo` (esquema: «una secuencia que se repetiría»).
  - «Esquivar a Marta» sale siempre (D-14): con el esquive disponible, `Marta Huida`; gastado, `Marta Atrapada`.
  - «Defenderse con el cuchillo» solo con el cuchillo en el inventario: con `cuchillo` guardado, `Marta Defensa`; con `cuchillo` usado, `Marta Desarme` (D-13).
  - La aparición se queda en su escena (recepción o consulta), y cada una distingue **primer y segundo encuentro** con tres casos (autor, 2026-12-03 y 2026-12-05, T-060; T-082):
    - **primer encuentro**;
    - **segundo, sin herida:** Samantha se ve otra vez acorralada y Marta le dice «Otra vez tú»;
    - **segundo, con `cuchillo` usado:** como el anterior, y Marta lleva el brazo vendado (esquema). Solo puede darse en el segundo encuentro.
  - Cómo sabe cada escena que ya hubo un encuentro: `Recepción Marta` lee `consulta` cerrada (D-17: se cierra en el enlace que lleva a `Expediente Completo`); `Expediente Completo` lee «Llave» en el inventario (se coge justo antes de `Recepción Marta`, D-12, y no se pierde, D-11). *Porqué:* no hace falta ninguna clave nueva en D-34.
  - *Porqué:* las salidas no dependen de dónde apareció: huir y defenderse vuelven al hall; la captura, a la 207.
- **D-40 La 207 (D-24)** (autor, 2026-12-05, T-060; T-088). `Habitación 207` solo se ve una vez: a la 207 se llega una única vez, en el segundo encuentro con Marta (C-03). Ofrece la cama, el escritorio y el baño (+1 en el enlace). Cama, escritorio y baño **no vuelven a `Habitación 207`**: cada uno termina con la llamada de Cheshire y ofrece:
  - las otras dos subescenas (al baño, con cordura +1 en el enlace, en cada visita, S-2);
  - «Acercarse a la puerta» (`207 Cheshire`: +10, y −10 si `escalera` es visitada, D-26);
  - «Ignorar a Cheshire» (`207 Ignorar`, −10).

  Todos esos enlaces pasan `habitacion_207` a explorada. La llamada depende de esa clave: con sin_explorar (primera subescena), «¿Estás ahí?» (base, el `.twee`); con explorada, Cheshire insiste con **un solo texto común** a las tres, `_frag/cap3/207/insiste` (regla 7). Las dos salidas llevan al hall (esquema).
  *Porqué:* volver a `Habitación 207` repetiría su texto de entrada (como las subescenas de las salas, D-20), y en el `.twee` la llamada llega al terminar cada subescena. El baño (+1) sigue a mano desde las otras dos. *Descartado:* el mini-hub de la versión anterior (`Habitación 207` con la llamada y los enlaces de la puerta) y que Cheshire llame nada más entrar.
- **D-41 El acertijo con Cheshire** se pregunta con un enlace en `Escalera`, que muestra `_frag/cap3/cheshire/acertijo` (pista y chiste de cuarta pared) y suma +5 (D-10). Se queda en un fragmento aparte (por si otro sitio lo vuelve a necesitar) y sin pasaje de ida y vuelta. *Antes:* también en `207 Cheshire`, con el puente «—¡Espera!» (T-089); se quitan los dos (T-153).
  - **En `207 Cheshire`, con un puente** (autor, 2026-12-09, T-060; T-089). Allí el diálogo termina con Cheshire echando a andar por el pasillo, así que el enlace muestra antes un puente propio de la 207 (Samantha la llama, «—¡Espera!», y Cheshire se detiene y se vuelve) y después el fragmento, que termina con su marcha. El puente está en el texto de `207 Cheshire`, no en el fragmento: en la escalera no hace falta. *Porqué:* sin él, Cheshire contestaría después de haberse ido; y meterlo en el fragmento rompería el texto común.
- **D-42 Escalera:** `Escalera` muestra `_frag/cap3/escalera/plan` (Cheshire esperaba) o `_frag/cap3/escalera/susto` (con las variantes de la mujer y de la 207 dentro), y termina siempre con `_frag/cap3/escalera/patio` (D-09).
  - **La línea de la 207** (autor, 2026-12-03 y 2026-12-09, T-060, DUDA de `escalera` opción b; T-085). Si `cheshire_207` es vista, en el susto Cheshire recuerda que ya le abrió la puerta de su cuarto. Sale tanto si Samantha se acercó a la puerta como si la ignoró, porque en los dos casos Cheshire la deja abierta. Solo puede darse en el susto: si Samantha pasó antes por la 207, Cheshire ya no esperaba en el hall (D-07).
- **D-43 Patio:** `Patio` no tiene vuelta al hall. Se elige entre el deportista (`Patio Deportista`, −10) y Cheshire (`Patio Cheshire`, +10). Desde el deportista, `Patio Sándwich` (si lo lleva) o `Patio Levantarse`, y los dos siguen a `Patio Cheshire`, que varía según `deportista`. `Salida Patio` es el vistazo atrás y lleva al epílogo.
- **D-44 Expediente con el lector común** (`docs/VERDAD.md`): `Consulta Archivador` abre la lectura; `Expediente` pagina; su enlace de cerrar va a `Expediente Completo` o a `Expediente Incompleto` según `$lectura's completo` (V-2). `Expediente Incompleto` deja volver a abrirlo (empieza en la página 1), revisar el escritorio o volver al hall; ni él ni `Consulta Archivador` vuelven a `Sala de Consulta` (D-20). La reacción V-4 es común (`_frag/verdad/1/reaccion`, T-049), y `Expediente Completo` la muestra con `_frag/verdad/reaccion`. Desaparece `Cerrar` del `.twee`.
  - **Dos textos del archivador** (autor, 2026-12-05, T-060; T-087). `Consulta Archivador` muestra un texto en la primera visita (Samantha encuentra su nombre) y otro en las siguientes (vuelve tras no leerlo o tras cerrarlo a medias, y va directa a la carpeta). Se distingue con las visitas al propio pasaje (`visits` de Harlowe 3.3.9: 1 en la primera), sin clave en D-34. *Porqué:* repetir el descubrimiento de su nombre en cada vuelta no tendría sentido, y no hace falta estado nuevo para algo que solo depende de haber estado allí.
- **D-45 Inicio** solo se ve una vez; las vueltas son `Hall`. Con guarda de primera vez muestra `_frag/cap3/estado_inicial` (claves de D-34 e inventario, desde `h2`; la cordura y la afinidad ya las pone `_frag/codigo/aplicar`). Cheshire tras la escalera es una variante de `Inicio`.
- **D-46 Sin añadido del cap. 3 a las reacciones al código** (`_frag/cap3/codigo/<r>`, `docs/CODIGO-ENCADENADO.md` §5 bis): D-32 cabe entero en las reacciones comunes (T-054).

## Decisiones pendientes

- **D-01 (decidida; pasada al código encadenado en T-027).** El cap. 3 lee su código de entrada con el mecanismo común de `shared/logic` (`_frag/codigo/comprobar` y `_frag/codigo/aplicar`, `docs/CODIGO-ENCADENADO.md` §5; hecho en T-026). Para empezar el cap. 3, el código es **una sola palabra**: el eslabón del cap. 2 (`bible/decisiones.md`). Del cap. 2 al 3 no viajan cordura ni afinidad: el cap. 3 las calcula al empezar (D-03; M-08).
  - **Qué lee el cap. 3 del eslabón:** `encuentro`, `herida`, `cuchillo`, `cheshire` y `fragmentos` (siempre 0), de `_datos/codigo/cap2`. Valen las 20 palabras antiguas (las 19 que genera el cap. 2 más UNKNOWN), con los valores reales de la tabla «Estado que llega del cap. 2». T-023 comprobó que las 19 que genera el cap. 2 ya son una por combinación completa: no hacen falta palabras nuevas del cap. 2.
  - **Qué cambia en el capítulo:** solo los pasajes de la clave. «Comprobación Código Capítulo 2» y «Configuración Variables Finales» del `.twee` se sustituyen por el contrato de §5 (T-005). El resto del diseño lee `$estado` y `$estado's heredado's cap2`, nunca el texto del código.
  - **Salida:** D-25.
- **D-02 (decidida; T-027).** UNKNOWN es un **código antiguo válido sin estado**: todas sus dimensiones son `desconocido`, la afinidad empieza en 50 y la cordura en 4, con `$codigo's sin_estado` a `true` (`docs/CODIGO-ENCADENADO.md` §6). Ningún código nuevo genera UNKNOWN, porque las 19 palabras que genera el `Final` del cap. 2 cubren una a una las 19 combinaciones alcanzables (T-023; `docs/CODIGO-ENCADENADO.md` §6). Reacción de Cheshire: D-32; qué ve el cap. 3 con cada dimensión `desconocido`: D-33 (en D-25).
- **D-23 (decidida):** el sándwich solo sirve para el deportista. No se puede comer.
- **D-25 (decidida, T-037):** el código de salida al cap. 4 sigue el contrato de `bible/decisiones.md` (T-033). Detalle, combinaciones alcanzables y casos `desconocido` en «D-25 Código de salida al cap. 4», más abajo.

### D-25 Código de salida al cap. 4 (T-037)

**Contrato** (`bible/decisiones.md`, «PALABRA y registro del cap. 3»; canon desde P-003, 2026-12-16; T-157). El código que enseña el epílogo es `PALABRA_REGISTRO_C_A` (M-04). Ya no lleva la palabra del cap. 2 delante: el cap. 3 copia su estado al registro.
- **PALABRA:** la de las 14 de T-032, una por combinación de fragmentos, cuchillo y dibujo al **terminar** el capítulo (tabla de abajo y «Combinaciones alcanzables»). **No transmite estado** (P-003): ningún capítulo la lee; solo resume el capítulo y dice que el código lo generó el cap. 3. El autor decidió mantener las 14 (2026-12-16, T-157).

| dimensión | valores | cuándo vale cada uno en el cap. 3 |
|---|---|---|
| fragmentos | 0, 1 | 1 si leyó el expediente **completo** (fragmento 1, M-11; D-17). Leerlo a medias da 0 |
| cuchillo | nunca, guardado, usado, perdido | **nunca:** no lo tenía al empezar (el cap. 3 no da ningún cuchillo). **guardado:** lo tiene y no lo ha usado contra Marta. **usado:** hirió a Marta una vez (M-15: herida reflejada) y lo conserva. **perdido:** hirió a Marta y en el segundo intento Marta se lo quitó (D-13) |
| dibujo | si, no | si cogió la hoja de la mesa de la cafetería (JUS-01, D-22). No se pierde en el capítulo (G-4) |

- **REGISTRO:** 15 posiciones y el carácter de control. Cada posición copia una clave **tal cual** (P-003, regla del registro 3), leída en el `Epílogo` al generar el código:

| Pos. | Dato | Clase | Valores | Clave que lee el `Epílogo` |
|---|---|---|---|---|
| 1 | Verdad (total) | estado | 0-6 (aquí 0 o 1) | `$estado's verdad` |
| 2 | Cuchillo | estado | nunca, guardado, usado, perdido | `c3's cuchillo` |
| 3 | Dibujo felino | estado | no, si | «Dibujo» en `$estado's inventario` |
| 4 | La mujer en el cap. 2 | hecho | no, si, desconocido | `h2's encuentro` |
| 5 | Herida en la cara en el cap. 2 | hecho | no, si, desconocido | `h2's herida` |
| 6 | Cuchillo en el cap. 2 | hecho | sin_ofrecer, rechazado, aceptado, utilizado, entregado, desconocido | `h2's cuchillo` |
| 7 | Cheshire en la planta 1 del cap. 2 | hecho | sin_encuentro, ignorada, enfadada, plan, desconocido | `h2's cheshire` |
| 8 | Salida | hecho | puerta, patio | `c3's salida` (**clave nueva**, D-34) |
| 9 | Valerie y el acertijo | hecho | sin_encontrar, encontrado, preguntado | `c3's acertijo` |
| 10 | Derek | hecho | sin_ayudar, levantado, sandwich | `c3's deportista` |
| 11 | Justin | hecho | sin_visitar, visitada, cola | `c3's cafeteria`, y `cola` si `c3's cola` es hecha |
| 12 | Expedientes del escritorio | hecho | sin_leer, leidos | `c3's expedientes` (**clave nueva**, D-34) |
| 13 | Cheshire en el hall | hecho | no, se_fue, esperando | `c3's cheshire_hall` |
| 14 | Encerrada en la 207 | hecho | sin_explorar, explorada | `c3's habitacion_207` |
| 15 | Escalera (Cheshire le enseñó el patio) | hecho | sin_visitar, visitada | `c3's escalera` |
| — | carácter de control | — | — | lo calcula `_frag/codigo/generar` con las 15 posiciones, C y A |

  - **Posiciones 13 y 14:** las añadió el autor (2026-12-16, T-157) por la regla «registrar de más».
    - `cheshire_hall` dice si Cheshire esperaba tras la escalera (no: no hubo plan en el cap. 2), si Samantha la siguió (esperando: fue a la escalera) o si eligió otra cosa (se_fue).
    - `habitacion_207` dice si acabó encerrada en la 207 (explorada), que da sentido a «parece que te gusta estar encerrada».
  - **Posición 15** (autor, 2026-12-16, T-163): `escalera` dice si Samantha visitó la escalera, es decir, si Cheshire le enseñó la puerta del patio (D-08, D-09). La necesita el cap. 4: a quien salió por la puerta, Cheshire solo lo espera en la valla rota si le enseñó el patio (borrador de los caps. 4-7, «Ubicaciones y escenas»). Antes solo se deducía con la salida por el patio o con `cheshire_hall` esperando.
    - **Versión anterior:** el registro de 14 posiciones (longitud 15) se generó en `master` antes de T-163, así que se acepta como versión antigua (regla del registro 5): en esos códigos la escalera vale `desconocido`. Qué hace el cap. 4 con ese valor lo decide su diseño.
  - **Posiciones 4-7 con UNKNOWN:** el registro escribe `desconocido`, no «no ocurrió». D-33 sigue valiendo **dentro** del cap. 3 (lo que se ve en pantalla), pero el registro copia el valor tal cual (`bible/decisiones.md`, reglas del registro 3 y lectura 5).
  - **Combinaciones imposibles entre posiciones** (Derek con el sándwich exige Justin «cola»; perdido exige Verdad 1; «Dibujo» exige Justin visitada; `habitacion_207` explorada exige un encierro): no se validan; el control detecta las copias equivocadas (`bible/decisiones.md`, «PALABRA y registro del cap. 3»).
- **C** (cordura final, 1-4) y **A** (palabra del tramo de afinidad) van como hasta ahora, y entran en el carácter de control.

**Lo que no se guarda, y por qué:** la lista de `bible/decisiones.md` («Lo que el cap. 3 no guarda»), salvo `cheshire_hall`, `habitacion_207` y `escalera`, que ahora se guardan (posiciones 13, 14 y 15). Se quedan fuera:
- el expediente a medias;
- los encuentros con Marta, el esquive y los encierros (ya en la cordura y el cuchillo);
- el susto y los aseos (la escalera se guarda desde T-163, posición 15);
- `cheshire_207`;
- el sándwich, el acertijo como objeto y la llave.

*Historia de D-25* (T-037, 2026-11-17, hasta P-003): el código era `P2_P3_C_A` y la salida no cruzaba porque ya estaba en la afinidad («si un capítulo futuro la necesita, se añade»). La necesita el cap. 4, que empieza en la fachada o en la tapia del patio según por dónde salió (borrador de los caps. 4-7), y P-003 la mete en el registro (posición 8). El resto de lo que quitó T-037 sigue igual: C y A fuera de la palabra; cuchillo con 4 valores.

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

Un código antiguo puede no transmitir una dimensión (`desconocido`, `_datos/codigo/cap2`; `docs/CODIGO-ENCADENADO.md` §6). Desde T-023 **solo UNKNOWN** llega con `desconocido`, y en todas las dimensiones; las demás palabras llevan su valor real (tabla «Estado que llega del cap. 2», actualizada en T-047). Regla del contrato (`bible/decisiones.md`, lectura 5): no se inventan decisiones que el jugador no tomó. **D-33 (autor, 2026-11-16, T-034): en el cap. 3, `desconocido` se lee siempre como «no ocurrió».** No cambia el número de combinaciones: cada caso acaba en uno de los valores ya contados.

| punto del cap. 3 | dimensión del cap. 2 | qué lo activa | con UNKNOWN (`desconocido`) |
|---|---|---|---|
| Afinidad inicial (M-08) | cuchillo, cheshire | tabla `afinidad_cap2` | cuenta 0: empieza en 50 (contrato) |
| Cordura inicial (D-03) | herida | `si` (BLOOD, REJECT) | cordura 4 (contrato) |
| Inventario inicial (M-12) | cuchillo | `aceptado` o `utilizado` | **sin cuchillo**: `cuchillo` nunca |
| Inicio: Cheshire espera tras la escalera; diálogo del plan fallido (D-07, D-09) | cheshire | `plan` (HELP, OUR-WAY, NO-ESCAPE) | **sin plan**: no espera; en la escalera, el susto |
| Aseos: arañazo en la cara | herida | `si` | **sin herida**: no hay arañazo |
| Aseos: herida en el antebrazo | cuchillo | `utilizado` o `entregado` (KNIFE, HOPE) | **no lo usó**: sin herida |
| Aseos: sangre en el filo | cuchillo | `utilizado` (KNIFE: lo usó y lo tiene) | sin sangre |
| Expediente: cicatriz reciente y antiguas (D-15, SAM-14) | cuchillo | `utilizado` o `entregado`, o herir a Marta en el cap. 3 | **no lo usó**: piel limpia, salvo que hiera a Marta en el cap. 3 |
| Escalera sin Cheshire: recuerdo de la mujer o inquietud | encuentro | `si` | **no la vio**: inquietud ante la oscuridad |
| Salida por la puerta: figura en la escalera | encuentro | `si` | **no la vio**: sin figura |
| Salida por el patio: figura en la ventana | encuentro | `si` | **no la vio**: sin figura |
| Código de entrada: reacción a UNKNOWN | todas (`sin_estado`) | UNKNOWN | D-32 |

*Para la implementación:* el capítulo compara cada dimensión con su valor positivo (`is "si"`, `is "plan"`, `is in (a:"aceptado","utilizado")`, `is in (a:"utilizado","entregado")`, `is "utilizado"`), nunca con el negativo. Así, `desconocido` cae solo en «no ocurrió». *Descartado:* una variante neutra propia para «no se sabe», que añade textos sin decisiones detrás.

### Propuesta para D-01 (y D-02, D-25), aprobada por el autor el 2026-11-08: una palabra por recorrido, sacada de una tabla común
> **Superada en parte (T-037).** Desde T-018 y T-026 el código es una cadena (M-04): esta propuesta sigue valiendo para el **primer eslabón** (frontera 2→3). Para la salida al cap. 4 manda «D-25 Código de salida al cap. 4» y `bible/decisiones.md`, que desde P-003 (2026-12-16) usan el registro posicional.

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

Fuente: `_datos/codigo/cap2` en `shared/logic/codigo_datos.twee` (T-023), con los **valores reales** que da el grafo de `Capitulo 2/fuente/` (`docs/CODIGO-ENCADENADO.md` §6; `tests/combinaciones/capitulo-2.json`). Actualizada en T-047 (2026-11-27). Las 19 palabras que genera el cap. 2 son una por combinación de `encuentro` × `herida` × `cuchillo` × `cheshire`; **solo UNKNOWN** lleva `desconocido`. Todas llevan `fragmentos` 0. Las cuatro últimas columnas son lo que el cap. 3 saca de ellas.

| código | encuentro (vio a la mujer) | herida (arañazo) | cuchillo | cheshire | cordura inicial (D-03) | afinidad inicial (M-08) | cuchillo en el cap. 3 (D-34) | Cheshire espera (D-07) |
|---|---|---|---|---|---|---|---|---|
| SPEED | no | no | sin_ofrecer | sin_encuentro | 4 | 50 | nunca | no |
| IGNORE | no | no | sin_ofrecer | ignorada | 4 | 45 | nunca | no |
| ANGRY | no | no | sin_ofrecer | enfadada | 4 | 40 | nunca | no |
| HELP | no | no | sin_ofrecer | plan | 4 | 60 | nunca | **sí** |
| SCARE | si | no | sin_ofrecer | sin_encuentro | 4 | 50 | nunca | no |
| BLOOD | si | si | sin_ofrecer | sin_encuentro | 3 | 50 | nunca | no |
| REJECT | si | si | rechazado | sin_encuentro | 3 | 45 | nunca | no |
| FEAR | si | no | rechazado | sin_encuentro | 4 | 45 | nunca | no |
| MY-WAY | no | no | rechazado | ignorada | 4 | 40 | nunca | no |
| MAD | no | no | rechazado | enfadada | 4 | 35 | nunca | no |
| OUR-WAY | no | no | rechazado | plan | 4 | 55 | nunca | **sí** |
| NOTHING | no | no | rechazado | sin_encuentro | 4 | 45 | nunca | no |
| HIDDEN | si | no | aceptado | sin_encuentro | 4 | 55 | guardado | no |
| CHANGE | no | no | aceptado | ignorada | 4 | 50 | guardado | no |
| CRAZY | no | no | aceptado | enfadada | 4 | 45 | guardado | no |
| NO-ESCAPE | no | no | aceptado | plan | 4 | 65 | guardado | **sí** |
| GRATEFUL | no | no | aceptado | sin_encuentro | 4 | 55 | guardado | no |
| KNIFE | si | no | utilizado | sin_encuentro | 4 | 55 | guardado | no |
| HOPE | si | no | entregado | sin_encuentro | 4 | 45 | nunca | no |
| UNKNOWN | desconocido | desconocido | desconocido | desconocido | 4 | 50 | nunca | no |

**Qué significa cada valor para el cap. 3:**
- `cheshire`: `plan` = aceptó el plan de distracción y corrió; `enfadada` = lo aceptó y se arrepintió; `ignorada` = ignoró la propuesta; `sin_encuentro` = no se cruzó con Cheshire en la planta 1 (tras ver a la mujer, Samantha solo puede ir a la consulta). Ya no existe «sin elección».
- `cuchillo`: `utilizado` = lo usó contra la mujer y lo conserva; `entregado` = lo usó contra la mujer y **después** se lo dio a Hartmann (en el cap. 2, «entregado» solo sale de «utilizado», `planta1_consulta.twee`). Así que en el cap. 3 **usó el cuchillo** quien llega con `utilizado` o `entregado`, y **lo tiene** quien llega con `aceptado` o `utilizado`.

**Qué cambia respecto a la versión anterior de esta tabla** (deducida de `final.twee`, con `?` donde la palabra no lo transmitía):
- La actitud de Cheshire tras ver a la mujer ya no es `?`: es `sin_encuentro` en SCARE, BLOOD, REJECT, FEAR, HIDDEN, KNIFE y HOPE. NOTHING y GRATEFUL pasan de «sin elección» a `sin_encuentro`. En la afinidad no cambia nada: `sin_encuentro` y `desconocido` cuentan 0.
- **HOPE vio a la mujer** (antes `?`): ve los atisbos de la mujer en la escalera, en las salidas y en el epílogo.
- **HOPE usó el cuchillo** (antes «¿usado antes? ?», que D-33 leía como «no lo usó»): **ve la herida del antebrazo en los aseos** (sin la sangre del filo, porque no lo tiene) **y las cicatrices al leer el expediente** (D-15, SAM-14). Es lo que el esquema llama «lo tenga o no actualmente».
- KNIFE ya marca que vio a la mujer. CHANGE, CRAZY y NO-ESCAPE son solo `aceptado`, no «aceptado o entregado».
- Cordura y afinidad de entrada no cambian.

## Conflictos con el canon

Una entrada por concepto. Estado: `pendiente de canonizar` / `canonizado` / `descartado (adaptado al canon)`.
Revisada el 2026-11-27 contra `bible/` tras T-016…T-020, T-024 y T-033: todo lo que pedía el esquema está canonizado tal como lo usa el diseño, sin cambios que choquen con ninguna decisión D-xx. C-17, la única zona que quedaba como **DUDA**, está canonizada desde T-058 (2026-12-01); no queda ninguna DUDA de canon.

| id | concepto | origen | canon que lo resuelve | tarea | zonas y fichas afectadas | estado |
|---|---|---|---|---|---|---|
| C-01 | Cafetería y biblioteca en la planta 1, con su gente (cola, cajera, gente sin rostro; recepcionista, lectores) | esquema (y enlaces vacíos del `.twee`) | HOS-06 [CANON]; gente sin rostro y figurantes en M-14 | T-016, T-019 | Cafetería, Cafetería Mesa, Cafetería Cola, Biblioteca, Biblioteca Pasillos | canonizado |
| C-02 | Aseos de la planta 1; puerta tras la escalera al patio; vitrina con candado de 4 cifras y llave «Puerta Principal» en recepción; arbustos y valla rota del patio | esquema (aseos y puerta del patio también en el `.twee`) | HOS-07 (aseos, espejo normal), HOS-08 (puerta al patio), HOS-09 (vitrina y llave; Marta no está, sin motivo canónico: D-28), HOS-04 ampliado (valla rota tras los arbustos) | T-016 | Aseos, Escalera, Recepción, Candado, Vitrina Abierta, Patio, Patio Cheshire | canonizado |
| C-03 | Cordura: niveles, tope 4, Game Over por debajo de 1; qué la mueve en el cap. 3 | esquema y decisiones del autor (2026-11-08) | M-05 con los nombres del esquema (Tranquila, Incómoda, Nerviosa, Pánico); el 0 es Game Over (M-10). M-05 dice que en el cap. 3 el Game Over no se alcanza: el grafo lo confirma (lo peor: 3 de entrada, −1 del susto y un solo encierro, porque con dos encuentros con Marta el primer esquive o el primer cuchillo siempre salen bien) | T-017 | HUD, Aseos, Escalera, opciones de Marta, Habitación 207 | canonizado |
| C-04 | Escena de Game Over: camisa de fuerza, tics, Hartmann tras la mirilla: «Lo siento, Sam…» | esquema | M-10 (AVISO C5 aceptado: no se dice que sea la mujer de la planta 3). Ficha común: T-050 | T-017 | Game Over (común) | canonizado |
| C-05 | Inventario y sus objetos: cuchillo, dibujo, sándwich, acertijo, llave | esquema | M-12 (qué se pierde y qué cruza: G-4, D-11, D-13, D-22, D-23) | T-018 | HUD, Aseos, Cafetería Mesa, Cafetería Cola, Biblioteca Pasillos, Candado, opciones de Marta, Patio Deportista | canonizado |
| C-06 | «Verdad»: hito al leer el expediente completo, que influye en el final de la historia | esquema | M-11 (6 fragmentos, orden y forma fijos; el expediente es el fragmento 1), M-09; aplicado en V-1…V-6 | T-018 | Consulta Archivador, Expediente, Expediente Completo, Expediente Incompleto, Epílogo (código) | canonizado |
| C-07 | Acertijo de la biblioteca y combinación 0812 | esquema | M-13: texto literal; 0812 sin significado en la historia (guiño del autor); motivo de la pelirroja en VAL-02 | T-018, T-019 | Biblioteca Pasillos, Candado, `_frag/cap3/cheshire/acertijo` | canonizado |
| C-08 | Chico de la sudadera negra, chica pelirroja, chico deportista: los tres expedientes de H-09 en persona | esquema | JUS-01…JUS-06, VAL-01…VAL-05, DER-01…DER-04; ningún nombre en el cap. 3 (JUS-02, VAL-04, DER-03); H-09 y H-15 | T-019 | Cafetería, Cafetería Mesa, Cafetería Dibujo, Cafetería Cola, Biblioteca Pasillos, Consulta Escritorio, Patio y sus ramas | canonizado |
| C-09 | Figurantes con papel: cajera, recepcionista de la biblioteca, enfermeros del patio | esquema | M-14: forman parte del lugar, sin nombre ni historia ni papel fuera de su escena | T-019 | Cafetería Cola, Biblioteca, Biblioteca Pasillos, Patio, Patio Sándwich | canonizado |
| C-10 | Samantha: siempre le gustó leer (cuatro libros); se sonroja con el chico; no lleva dinero | esquema | SAM-12 (libros y sin dinero; AVISO C5 aceptado), SAM-03 (la amnesia es de lo vivido), JUS-01 (el sonrojo) | T-020 | Biblioteca Pasillos, Cafetería, Cafetería Cola | canonizado |
| C-11 | Heridas reflejadas: herir a la mujer (cap. 2) o a Marta (cap. 3) abre la misma herida en el antebrazo; cicatrices antiguas | esquema y `.twee` | M-15 y SAM-13 (antebrazo derecho, idéntica y fresca; nunca se explica), SAM-14 (cicatrices antiguas con las condiciones de D-15; si no, piel limpia y la duda); H-12 sigue abierto como hilo, sin bloquear | T-020 | Aseos, Marta Defensa, `_frag/verdad/1/reaccion` (T-049) | canonizado |
| C-12 | Revelación al lector del expediente de Samantha (SAM-07, HAR-07, MAR-06) | `.twee` | SAM-07 pasa a `[SPOILER HASTA EL FRAGMENTO 1]`; M-11: ningún texto ajeno al fragmento 1 los adelanta (V-5) | T-020 | Consulta Archivador, Expediente (páginas comunes, T-049), Expediente Incompleto, frases de Marta | canonizado |
| C-15 | Contrato de estado entre capítulos (entrada del cap. 2; salida al cap. 4) | esquema y `.twee` | `bible/decisiones.md` (T-033; P-003, registro posicional), M-04; aplicado en D-25 (T-037, T-157) y en «Estado que llega del cap. 2» (T-047) | T-018, T-033, T-156 | Recapitulación, `_frag/cap3/estado_inicial`, Epílogo | canonizado |
| C-16 | Afinidad con Cheshire: sube al hacerle caso y baja al llevarle la contraria; clave para el final; se cuenta desde el cap. 2 | añadido del autor al esquema (2026-11-08) | M-08 (0-100, tramos, pasos, oculta) y M-09 (sentido, spoiler); aplicada en D-26 y D-27. | T-024 | menú del hall, Escalera, 207 Cama, 207 Escritorio, 207 Baño, 207 Cheshire, opciones de Marta, Expediente, Patio, salidas, Epílogo (código) | canonizado |
| C-17 | Cómo enseña el epílogo el código de salida. El esquema pide que los arañazos de la mujer «formen una palabra» que permita saber en el cap. 4 lo que ha ocurrido, pero desde M-04 el código tiene varias piezas (`PALABRA_REGISTRO_C_A` desde P-003; antes la cadena `P2_P3_C_A`), no una palabra | esquema y M-04 | M-04, «Cómo aparece dentro de la ficción» (opción d): los arañazos forman el código entero, con los «_»; el código sale una sola vez, completo, al final del epílogo y dentro de la ficción, en texto legible como el papel del cap. 2, y la narración no explica las piezas. MUJ-07 (AVISO C5 aceptado: que la mujer «anote» lo ocurrido insinúa MUJ-05, sin explicarlo). Descartadas (b) y (c) (motivos en M-04) | T-058 | Epílogo | canonizado |

(C-13 y C-14 se reservaron para la estatua y las cicatrices antiguas; se tratan como decisiones D-19 y D-16, y solo pasan a conflicto si la decisión exige cambiar el canon.)

## Diferencias con el `.twee` actual

`Capitulo 3/deployment/Capitulo 3 -  La Huida.twee` tiene 50 pasajes, más `StoryTitle`, `StoryData` y la hoja de estilos. Se reescribe entero (G-1). De él se recupera **texto de base** para las fichas (G-3), no su estructura. Diferencias generales:
- **Estado:** las más de 30 variables sueltas de `Variables Globales` (`$aseos_disponibles`, `$cheshire_escaleras`, `$marta_herida`…) pasan a `$estado's cap3` con enums (D-34, regla 5).
- **Menús:** desaparecen los arrays de strings con enlaces de `Salir`, `Escaleras`, `Marta` y `Puerta Principal` (regla 6). Hay un solo menú, en el hall (D-06, D-35).
- **Cambios de estado:** en el `.twee`, `Marta` resta cordura y `Escaleras` marca el patio sin guarda, cada vez que se muestran. Pasan a guardas de primera vez o a enlaces (D-36, regla 4).
- **Piezas comunes:** código, HUD, cordura, Game Over, Verdad y aviso viven en `shared/` (T-022, T-026, T-039, T-043, T-044).
- Las etiquetas de estilo del `.twee` (`escena-sin-titulo`, `hud`, `escena-principal`) y su hoja de estilos son de arquitectura (T-005); el diseño solo fija `no-hud` y las etiquetas de arranque.

| pasaje del `.twee` | qué pasa | pasaje del diseño | porqué |
|---|---|---|---|
| Variables Globales (`startup`) | desaparece | `_frag/cap3/estado_inicial` | estado agrupado y con guarda (D-34, D-45) |
| Recapitulación | se queda (base del texto) | Recapitulación | su enlace usa `_frag/codigo/comprobar`; etiquetas `inicio-capitulo` y `pedir-codigo` (T-044, T-039) |
| Comprobación Código Capítulo 2, Configuración Variables Finales | desaparecen | `Comprobación del código` (común) y `_frag/codigo/aplicar` | contrato del código encadenado (D-01, T-026) |
| Código Erróneo, Código Desconocido, Código Válido | salen del capítulo | reacciones comunes `_frag/codigo/reaccion/<r>` (T-054) | comunes a todos los capítulos (T-044); son la base de sus fichas, sin «vuelve a verme» (D-32) ni el papel |
| Nuevo código | pasa a variante | Recapitulación | es la segunda petición del código, no una reacción: al reintentar se vuelve a `pedir-codigo` (T-054, DUDA-10 a) |
| HUD (`header`) | desaparece | `HUD` común | T-022 |
| Inicio | se queda; cambia | Inicio | Marta se va (D-28) y la estatua (D-19) se quedan; el menú pasa a `_frag/cap3/hall/menu` |
| Cheshire Hall | pasa a variante | Inicio | Cheshire tras la escalera solo en Inicio (D-07, D-45) |
| Salir | cambia de papel | Hall y `_frag/cap3/hall/hartmann` | es la vuelta al hall: hub único (D-06); Hartmann, una vez (S-3) |
| Puerta Principal | se queda; cambia | Puerta Principal y Salida Puerta | sin menú propio (D-06); se quitan «las enfermeras en recepción» (D-28); con la llave, `Salida Puerta` (D-37) |
| Recepcion (vacío) | nuevo | Recepción, Candado, Vitrina Abierta, Candado Fallido, Recepción Marta | esquema; D-12, D-28, D-38 |
| Aseos, Aseos - Cuchillo, Aseos - Herida, Aseos - Sin Cuchillo, Aseos - Sin Incidentes | se unen | Aseos | variantes con `(if:)` en un solo pasaje (regla 7), más la herida por Marta (D-30); se quita el espejo «rajado en una esquina» (D-30) |
| Cafeteria (vacío) | nuevo | Cafetería, Cafetería Mesa, Cafetería Dibujo, Cafetería Cola | esquema; D-20, D-22, D-23 |
| Biblioteca (vacío) | nuevo | Biblioteca, Biblioteca Pasillos | esquema; D-21 |
| Escaleras, Cheshire Escaleras, Susto Escaleras, Susto Escaleras Version 2 | se reorganizan | Escalera, `_frag/cap3/escalera/plan`, `_frag/cap3/escalera/susto`, `_frag/cap3/escalera/patio` | los dos sustos (con y sin la mujer) son una variante de un fragmento (regla 7); final común (D-09, D-42); sin menú propio |
| Sala de Consulta | se queda | Sala de Consulta | — |
| Escritorio | se renombra; cambia | Consulta Escritorio | el nombre chocaba con `Escritorio 207`; D-31 quita «autodestrucción», «riesgo elevado de conducta autolesiva» y «trazos torpes» |
| Archivador | se renombra | Consulta Archivador | abre la lectura con el lector común (D-44) |
| Expediente, Página 1, Página 2, Página 3 | cambian | Expediente; las páginas, a `shared/verdad/` (`_frag/verdad/1/pagina/1…3`) | lector común; el fragmento se escribe una vez (M-11, T-043, T-029, T-049) |
| Cerrar | desaparece | (el enlace de cerrar de Expediente) | la decisión completo o incompleto va en el enlace (D-44); deja de mezclar el expediente con Marta |
| Expediente Completo, Expediente Incompleto | se quedan | Expediente Completo, Expediente Incompleto | V-2, V-3, V-5 |
| Cicatriz, Sin Cicatriz | salen del capítulo | `_frag/verdad/1/reaccion` (común) | la reacción va con el fragmento 1, no con el cap. 3 (V-4, T-049) |
| Marta | desaparece | `_frag/cap3/marta/opciones` | ya no resta cordura sin más ni pinta un menú; las opciones se muestran desde las dos apariciones (D-39) |
| Huida, Atrapada, Defensa, Perder cuchillo | se renombran | Marta Huida, Marta Atrapada, Marta Defensa, Marta Desarme | D-13, D-14, D-29 (herida reflejada) |
| Habitacion 207 | se queda; cambia | Habitación 207 | se ve una sola vez (D-24, D-40); «el dolor en el brazo» solo si tiene la herida (variante de la ficha) |
| Cama, Baño, Escritorio 207 | se renombran | 207 Cama, 207 Baño, 207 Escritorio | no vuelven a `Habitación 207`: terminan con la llamada de Cheshire, como el `.twee`, y enlazan entre sí y con la puerta (D-40); el baño suma +1 (S-2) |
| Ignorar | se renombra | 207 Ignorar | sale al hall (esquema), no a `Pasillo 207` |
| Puerta 207 (vacío) | nuevo | 207 Cheshire | esquema: reproche o burla; acertijo (D-10, D-41) |
| Pasillo 207 (vacío) | desaparece | — | la 207 sale directamente al hall |
| Patio (vacío) | nuevo | Patio, Patio Deportista, Patio Sándwich, Patio Levantarse, Patio Cheshire, Salida Patio | esquema; D-43 |
| (no existía) | nuevo | Salida Puerta, Epílogo | el capítulo no terminaba: no había llave ni epílogo |
| StoryStylesheet | fuera del diseño | — | estilo, de arquitectura (T-005) |

## Piezas comunes

No están en `Capitulo 3/fuente/`, así que no van en la tabla «Pasajes» (`comprobar_grafo.py` solo lee `fuente/`). Las transiciones del capítulo **hacia** ellas sí van en «Transiciones», porque el código las tendrá. No se rediseñan aquí: sus fichas son T-049 (Verdad), T-050 (Game Over), T-052 (aviso) y T-054 (reacciones al código).

| pieza | dónde vive | qué hace en el cap. 3 |
|---|---|---|
| `Aviso de contenido` | shared/aviso/ (implementacion, T-053) | pasaje de arranque; «Continuar» va al pasaje con la etiqueta inicio-capitulo (Recapitulación) |
| `Comprobación del código` | shared/juego/codigo_reaccion.twee | reacción común de Cheshire (_frag/codigo/reaccion/<r>, shared/comun/, T-054/T-055); válido: aplica el código y va a primera-escena (Inicio); no válido: vuelve a pedir-codigo (Recapitulación) |
| `_frag/codigo/comprobar` | shared/logic/codigo.twee | valida el código (en el enlace de Recapitulación) |
| `_frag/codigo/generar` | shared/logic/codigo.twee | código de salida P2_P3_C_A (Epílogo) |
| `HUD` | shared/juego/juego.twee | cordura e inventario, solo; no sale en los pasajes no-hud |
| `_frag/cordura/cambiar` | shared/juego/juego.twee | suma _delta a la cordura y acota 0-4 |
| `_frag/afinidad/cambiar` | shared/juego/juego.twee (T-057) | suma _delta a la afinidad y acota 0-100 (M-08) |
| `Game Over` | shared/comun/game_over.twee (T-050/T-051); desvío en shared/juego | se llega solo, por el desvío, con cordura 0 (D-05); reinicia el capítulo desde el aviso |
| `_frag/verdad/enlace_abrir` | shared/logic/verdad.twee | enlace que abre el siguiente fragmento (el 1 en el cap. 3) y va a Expediente |
| `_frag/verdad/pagina` | shared/logic/verdad.twee | página actual |
| `_frag/verdad/navegacion` | shared/logic/verdad.twee | anterior y siguiente |
| `_frag/verdad/completar` | shared/logic/verdad.twee | suma la Verdad si la lectura fue completa |
| `_frag/verdad/reaccion` | shared/logic/verdad.twee | muestra _frag/verdad/1/reaccion (V-4; texto en shared/verdad/, T-049) |

## Pasajes

Abreviaturas: `c3` = `$estado's cap3` (D-34); `h2` = `$estado's heredado's cap2` (lo escribe `_frag/codigo/aplicar`); `inv` = `$estado's inventario`; «afinidad» y «cordura» = `$estado's afinidad` y `$estado's cordura`, siempre con `_frag/afinidad/cambiar` y `_frag/cordura/cambiar`. Etiquetas: `Recapitulación` lleva `inicio-capitulo`, `pedir-codigo` y `no-hud`; `Inicio`, `primera-escena`; `Expediente` y `Epílogo`, `no-hud`; `_datos/cap3/destinos`, `biblioteca datos`; los `_frag/`, `biblioteca fragmento`. Las fichas existen en estado `esqueleto` desde el 2026-11-27.

| pasaje | tipo | ficha | lee | escribe | decisiones |
|---|---|---|---|---|---|
| Recapitulación | escena | diseno/cap3/fichas/recapitulacion.md | $codigo | $codigo (en el enlace, con _frag/codigo/comprobar) | D-01, D-32, D-46 |
| Inicio | hub | diseno/cap3/fichas/inicio.md | h2's cheshire; c3's cheshire_hall | c3 e inv (guarda de primera vez, con _frag/cap3/estado_inicial) | D-06, D-07, D-19, D-28, D-45 |
| _frag/cap3/estado_inicial | fragmento | diseno/cap3/fichas/estado-inicial.md | h2 (cuchillo, cheshire) | c3 (todas las claves), inv (Cuchillo) | D-03, D-33, D-34, D-45; M-12 |
| _datos/cap3/destinos | datos | diseno/cap3/fichas/destinos.md | — | tabla de destinos del hall (texto y pasaje) | D-06, D-35 |
| _frag/cap3/hall/menu | fragmento | diseno/cap3/fichas/hall-menu.md | c3 (puerta, aseos, escalera, consulta, cheshire_hall), inv (Llave) | en el enlace: c3's cheshire_hall; afinidad +10 | D-06, D-07, D-08, D-12, D-26, D-35, D-37 |
| Hall | hub | diseno/cap3/fichas/hall.md | c3's consulta | c3's consulta (hartmann_sale a abierta, guarda) | D-06, S-3 |
| _frag/cap3/hall/hartmann | fragmento | diseno/cap3/fichas/hall-hartmann.md | — | — | D-06, S-3 |
| Puerta Principal | escena | diseno/cap3/fichas/puerta-principal.md | c3's puerta | c3's puerta (guarda) | D-28, D-37 |
| Salida Puerta | escena | diseno/cap3/fichas/salida-puerta.md | h2's encuentro | afinidad −10 y c3's salida = puerta (en el enlace al epílogo) | D-26, D-36, D-37 |
| Recepción | escena | diseno/cap3/fichas/recepcion.md | c3's recepcion | c3's recepcion (guarda) | D-12, D-28, D-38 |
| Candado | escena | diseno/cap3/fichas/candado.md | — | inv (Llave, en el enlace del acierto) | D-38; M-13 |
| Vitrina Abierta | escena | diseno/cap3/fichas/vitrina-abierta.md | — | — | D-12, D-38 |
| Candado Fallido | escena | diseno/cap3/fichas/candado-fallido.md | — | — | D-38 |
| Recepción Marta | escena | diseno/cap3/fichas/recepcion-marta.md | c3 (cuchillo, consulta) | — | D-12, D-28, D-39 |
| Aseos | escena | diseno/cap3/fichas/aseos.md | h2 (herida, cuchillo), inv, c3 (aseos, cuchillo) | c3's aseos, cordura +1 (guarda); c3's consulta (enlace) | D-29, D-30, D-33, D-36; HOS-07, M-15 |
| Cafetería | escena | diseno/cap3/fichas/cafeteria.md | c3 (cafeteria, cola), inv (Dibujo) | c3's cafeteria (guarda); c3's consulta (enlace) | D-20, D-36; HOS-06, M-14 |
| Cafetería Mesa | escena | diseno/cap3/fichas/cafeteria-mesa.md | c3's cola | inv (Dibujo, en el enlace); c3's consulta (enlace) | D-20, D-22, D-36; JUS-01 |
| Cafetería Dibujo | escena | diseno/cap3/fichas/cafeteria-dibujo.md | c3's cola | c3's consulta (enlace) | D-20, D-22, D-36; JUS-01 |
| Cafetería Cola | escena | diseno/cap3/fichas/cafeteria-cola.md | c3's cola, inv (Dibujo) | c3's cola, inv (Sándwich) (guarda); c3's consulta (enlace) | D-20, D-23, D-36; JUS-01, SAM-12 |
| Biblioteca | escena | diseno/cap3/fichas/biblioteca.md | c3 (biblioteca, acertijo) | c3's biblioteca (guarda); c3's consulta (enlace) | D-21; HOS-06, SAM-12 |
| Biblioteca Pasillos | escena | diseno/cap3/fichas/biblioteca-pasillos.md | c3's acertijo | c3's acertijo, inv (Acertijo) (guarda); c3's consulta (enlace) | D-21, D-36; VAL-01, M-13, SAM-12 |
| Escalera | escena | diseno/cap3/fichas/escalera.md | c3 (escalera, cheshire_hall, acertijo), inv (Llave) | c3's escalera, cordura −1 si susto (guarda); en el enlace: c3's acertijo, afinidad +5 | D-07, D-08, D-09, D-10, D-36, D-41, D-42 |
| _frag/cap3/escalera/plan | fragmento | diseno/cap3/fichas/escalera-plan.md | — | — | D-07, D-09, D-42 |
| _frag/cap3/escalera/susto | fragmento | diseno/cap3/fichas/escalera-susto.md | h2's encuentro, c3's cheshire_207 | — | D-09, D-42, D-33 |
| _frag/cap3/escalera/patio | fragmento | diseno/cap3/fichas/escalera-patio.md | — | — | D-08, D-09, D-42; HOS-08 |
| _frag/cap3/cheshire/acertijo | fragmento | diseno/cap3/fichas/cheshire-acertijo.md | — | — | D-10, D-41; M-13 |
| Sala de Consulta | escena | diseno/cap3/fichas/consulta.md | — | — | D-17 |
| Consulta Escritorio | escena | diseno/cap3/fichas/consulta-escritorio.md | c3's expedientes | c3's expedientes = leidos (guarda) | D-20, D-31; H-09 |
| Consulta Archivador | escena | diseno/cap3/fichas/consulta-archivador.md | $estado's verdad (lector); visitas al pasaje (visits) | $lectura (lector, en el enlace) | V-1, V-5, D-20, D-44 |
| Expediente | escena | diseno/cap3/fichas/expediente.md | $lectura | en el enlace de cerrar: $estado's verdad (lector), si completo c3's consulta y afinidad −5 | V-2, V-3, D-17, D-36, D-44 |
| Expediente Incompleto | escena | diseno/cap3/fichas/expediente-incompleto.md | — | $lectura (lector, en el enlace) | V-2, V-5, D-20, D-44 |
| Expediente Completo | escena | diseno/cap3/fichas/expediente-completo.md | c3's cuchillo, h2's cuchillo, inv (Llave) | — | V-3, V-4, D-15, D-39, D-44 |
| _frag/cap3/marta/opciones | fragmento | diseno/cap3/fichas/marta-opciones.md | c3 (esquive, cuchillo), inv (Cuchillo) | en los enlaces: c3 (esquive, cuchillo), inv, cordura −1, afinidad +10 | D-13, D-14, D-26, D-36, D-39 |
| Marta Huida | escena | diseno/cap3/fichas/marta-huida.md | — | — | D-14, D-39 |
| Marta Atrapada | escena | diseno/cap3/fichas/marta-atrapada.md | — | — | D-11, D-14, D-39 |
| Marta Defensa | escena | diseno/cap3/fichas/marta-defensa.md | — | — | D-29, D-39; M-15, SAM-13 |
| Marta Desarme | escena | diseno/cap3/fichas/marta-desarme.md | — | — | D-11, D-13, D-39 |
| Habitación 207 | escena | diseno/cap3/fichas/habitacion-207.md | h2's cuchillo, c3's cuchillo | cordura +1 (en el enlace del baño) | D-24, D-40, S-2 |
| 207 Cama | escena | diseno/cap3/fichas/207-cama.md | c3 (habitacion_207, escalera) | en los enlaces: c3's habitacion_207, cordura +1 (baño), afinidad (puerta) | D-24, D-26, D-40, S-2 |
| 207 Escritorio | escena | diseno/cap3/fichas/207-escritorio.md | c3 (habitacion_207, escalera) | en los enlaces: c3's habitacion_207, cordura +1 (baño), afinidad (puerta) | D-24, D-26, D-40, S-2 |
| 207 Baño | escena | diseno/cap3/fichas/207-bano.md | c3 (habitacion_207, escalera) | en los enlaces: c3's habitacion_207, afinidad (puerta) | D-24, D-26, D-40, S-2 |
| _frag/cap3/207/insiste | fragmento | diseno/cap3/fichas/207-insiste.md | — | — | D-40 |
| 207 Ignorar | escena | diseno/cap3/fichas/207-ignorar.md | — | en el enlace: c3's cheshire_207 | D-26, D-40, D-42 |
| 207 Cheshire | escena | diseno/cap3/fichas/207-cheshire.md | c3's escalera | c3's cheshire_207 (en el enlace de volver al hall) | D-26, D-40, D-42 |
| Patio | escena | diseno/cap3/fichas/patio.md | — | en los enlaces: afinidad −10 o +10 | D-26, D-43; HOS-04, M-14 |
| Patio Deportista | escena | diseno/cap3/fichas/patio-deportista.md | inv (Sándwich) | en los enlaces: c3's deportista, inv (Sándwich) | D-23, D-43; DER-01 |
| Patio Sándwich | escena | diseno/cap3/fichas/patio-sandwich.md | — | — | D-23, D-43; DER-01 |
| Patio Levantarse | escena | diseno/cap3/fichas/patio-levantarse.md | — | — | D-43; DER-01 |
| Patio Cheshire | escena | diseno/cap3/fichas/patio-cheshire.md | c3's deportista | — | D-26, D-43; HOS-04 |
| Salida Patio | escena | diseno/cap3/fichas/salida-patio.md | h2's encuentro | afinidad +10 y c3's salida = patio (en el enlace al epílogo) | D-26, D-36, D-43 |
| Epílogo | escena | diseno/cap3/fichas/epilogo.md | $estado's verdad, inv (Dibujo), h2 (encuentro, herida, cuchillo, cheshire), c3 (cuchillo, salida, acertijo, deportista, cafeteria, cola, expedientes, cheshire_hall, habitacion_207, escalera) | $codigo_final (con _frag/codigo/generar) | D-25; C-17 (M-04, MUJ-07) |

## Grafo

Flechas continuas: las de la tabla «Transiciones» (`comprobar_grafo.py` las compara). Flechas punteadas: las que hacen solas las piezas comunes (etiquetas `inicio-capitulo`, `primera-escena` y `pedir-codigo`, desvío al Game Over y reinicio); no salen en la tabla porque el código del capítulo no las contiene.

```mermaid
flowchart TD
  subgraph entrada["Clave"]
    p1["Recapitulación"]
  end
  subgraph hall["Hall"]
    p2["Inicio"]
    p3["_frag/cap3/estado_inicial"]
    p4["_datos/cap3/destinos"]
    p5["_frag/cap3/hall/menu"]
    p6["Hall"]
    p7["_frag/cap3/hall/hartmann"]
  end
  subgraph puerta["Puerta principal y recepción"]
    p8["Puerta Principal"]
    p9["Salida Puerta"]
    p10["Recepción"]
    p11["Candado"]
    p12["Vitrina Abierta"]
    p13["Candado Fallido"]
  end
  subgraph salas["Aseos, cafetería y biblioteca"]
    p15["Aseos"]
    p16["Cafetería"]
    p17["Cafetería Mesa"]
    p18["Cafetería Dibujo"]
    p19["Cafetería Cola"]
    p20["Biblioteca"]
    p21["Biblioteca Pasillos"]
  end
  subgraph escalera["Escalera"]
    p22["Escalera"]
    p23["_frag/cap3/escalera/plan"]
    p24["_frag/cap3/escalera/susto"]
    p25["_frag/cap3/escalera/patio"]
    p26["_frag/cap3/cheshire/acertijo"]
  end
  subgraph consulta["Consulta y expediente"]
    p27["Sala de Consulta"]
    p28["Consulta Escritorio"]
    p29["Consulta Archivador"]
    p30["Expediente"]
    p31["Expediente Incompleto"]
    p32["Expediente Completo"]
  end
  subgraph marta["Marta"]
    p14["Recepción Marta"]
    p33["_frag/cap3/marta/opciones"]
    p34["Marta Huida"]
    p35["Marta Atrapada"]
    p36["Marta Defensa"]
    p37["Marta Desarme"]
  end
  subgraph h207["Habitación 207"]
    p38["Habitación 207"]
    p39["207 Cama"]
    p40["207 Escritorio"]
    p41["207 Baño"]
    p42["207 Ignorar"]
    p43["207 Cheshire"]
    p51["_frag/cap3/207/insiste"]
  end
  subgraph patio["Patio"]
    p44["Patio"]
    p45["Patio Deportista"]
    p46["Patio Sándwich"]
    p47["Patio Levantarse"]
    p48["Patio Cheshire"]
    p49["Salida Patio"]
  end
  subgraph fin["Final"]
    p50["Epílogo"]
  end
  subgraph comunes["Piezas comunes (shared/)"]
    c1["Aviso de contenido"]
    c2["Comprobación del código"]
    c3["_frag/codigo/comprobar"]
    c4["_frag/codigo/generar"]
    c5["HUD"]
    c6["_frag/cordura/cambiar"]
    c7["_frag/afinidad/cambiar"]
    c8["Game Over"]
    c9["_frag/verdad/enlace_abrir"]
    c10["_frag/verdad/pagina"]
    c11["_frag/verdad/navegacion"]
    c12["_frag/verdad/completar"]
    c13["_frag/verdad/reaccion"]
    c14["_frag/comun/recapitulacion/primera"]
    c15["_frag/comun/recapitulacion/reintento"]
    c16["_frag/comun/dibujo"]
  end
  p1 --> c3
  p1 --> c2
  p1 --> c14
  p1 --> c15
  p18 --> c16
  p2 --> p3
  p2 --> p5
  p6 --> p7
  p6 --> p5
  p5 --> p4
  p5 --> p8
  p5 --> p9
  p5 --> p10
  p5 --> p15
  p5 --> p16
  p5 --> p20
  p5 --> p22
  p5 --> p27
  p5 --> p44
  p5 --> c7
  p8 --> p6
  p9 --> c7
  p9 --> p50
  p10 --> p11
  p10 --> p6
  p11 --> p12
  p11 --> p13
  p11 --> p10
  p13 --> p11
  p13 --> p10
  p12 --> p14
  p14 --> p33
  p15 --> c6
  p15 --> p6
  p16 --> p17
  p16 --> p19
  p16 --> p6
  p17 --> p18
  p17 --> p19
  p17 --> p6
  p18 --> p19
  p18 --> p6
  p19 --> p17
  p19 --> p6
  p20 --> p21
  p20 --> p6
  p21 --> p6
  p22 --> p23
  p22 --> p24
  p22 --> c6
  p22 --> p25
  p22 --> p26
  p22 --> c7
  p22 --> p6
  p27 --> p28
  p27 --> p29
  p27 --> p6
  p28 --> p29
  p28 --> p6
  p29 --> c9
  p29 --> p30
  p29 --> p28
  p29 --> p6
  p30 --> c10
  p30 --> c11
  p30 --> c12
  p30 --> p32
  p30 --> p31
  p30 --> c7
  p31 --> c9
  p31 --> p30
  p31 --> p28
  p31 --> p6
  p32 --> c13
  p32 --> p33
  p33 --> p34
  p33 --> p35
  p33 --> p36
  p33 --> p37
  p33 --> c6
  p33 --> c7
  p34 --> p6
  p36 --> p6
  p35 --> p38
  p37 --> p38
  p38 --> p39
  p38 --> p40
  p38 --> p41
  p38 --> c6
  p39 --> p40
  p39 --> p41
  p39 --> c6
  p39 --> p43
  p39 --> p42
  p39 --> c7
  p39 --> p51
  p40 --> p39
  p40 --> p41
  p40 --> c6
  p40 --> p43
  p40 --> p42
  p40 --> c7
  p40 --> p51
  p41 --> p39
  p41 --> p40
  p41 --> p43
  p41 --> p42
  p41 --> c7
  p41 --> p51
  p42 --> p6
  p43 --> p6
  p44 --> p45
  p44 --> p48
  p44 --> c7
  p45 --> p46
  p45 --> p47
  p46 --> p48
  p47 --> p48
  p48 --> p49
  p49 --> c7
  p49 --> p50
  p50 --> c4
  c1 -.->|"Continuar (inicio-capitulo)"| p1
  c2 -.->|"válido (primera-escena)"| p2
  c2 -.->|"no válido (pedir-codigo)"| p1
  p22 -.->|"cordura 0"| c8
  p35 -.->|"cordura 0"| c8
  p37 -.->|"cordura 0"| c8
  c8 -.->|"volver a empezar"| c1
```

## Transiciones

La condición es texto libre. «en el enlace» = el cambio va dentro del `(link:)` que hace la transición (regla 4). Las flechas a `_frag/…` son `(display:)`.

| de | a | condición |
|---|---|---|
| Recapitulación | _frag/codigo/comprobar | en el enlace de enviar el código |
| Recapitulación | Comprobación del código | enlace de enviar el código |
| Recapitulación | _frag/comun/recapitulacion/primera | primera petición: el texto, común con el cap. 4 (T-196) |
| Recapitulación | _frag/comun/recapitulacion/reintento | ya hay un código cargado: el texto, común con el cap. 4 (T-196) |
| Inicio | _frag/cap3/estado_inicial | primera vez (aún no existe c3) |
| Inicio | _frag/cap3/hall/menu | siempre; antes, Cheshire tras la escalera si cheshire_hall es esperando |
| Hall | _frag/cap3/hall/hartmann | consulta es hartmann_sale (una vez: pasa a abierta) |
| Hall | _frag/cap3/hall/menu | siempre |
| _frag/cap3/hall/menu | _datos/cap3/destinos | siempre |
| _frag/cap3/hall/menu | Puerta Principal | sin la Llave |
| _frag/cap3/hall/menu | Salida Puerta | con la Llave (D-37) |
| _frag/cap3/hall/menu | Recepción | puerta visitada y sin la Llave (D-12) |
| _frag/cap3/hall/menu | Aseos | aseos sin_visitar |
| _frag/cap3/hall/menu | Cafetería | siempre |
| _frag/cap3/hall/menu | Biblioteca | siempre |
| _frag/cap3/hall/menu | Escalera | escalera sin_visitar; con cheshire_hall esperando, el texto es acercarse a Cheshire (+10) |
| _frag/cap3/hall/menu | Sala de Consulta | consulta abierta |
| _frag/cap3/hall/menu | Patio | escalera visitada (D-08) |
| _frag/cap3/hall/menu | _frag/afinidad/cambiar | en el enlace de la escalera con cheshire_hall esperando (+10); cualquier otro destino pone cheshire_hall a se_fue |
| Puerta Principal | Hall | siempre |
| Salida Puerta | _frag/afinidad/cambiar | en el enlace al epílogo (−10) |
| Salida Puerta | Epílogo | siempre |
| Recepción | Candado | inspeccionar el candado |
| Recepción | Hall | volver |
| Candado | Vitrina Abierta | combinación 0812 (en el enlace: Llave al inventario) |
| Candado | Candado Fallido | otra combinación, o el campo vacío |
| Candado | Recepción | soltar el candado (volver sin probar) |
| Candado Fallido | Candado | volver a intentarlo |
| Candado Fallido | Recepción | dejarlo |
| Vitrina Abierta | Recepción Marta | salir de la recepción (D-12) |
| Recepción Marta | _frag/cap3/marta/opciones | siempre |
| Aseos | _frag/cordura/cambiar | primera visita (+1) |
| Aseos | Hall | volver (en el enlace: consulta oculta pasa a hartmann_sale) |
| Cafetería | Cafetería Mesa | sin el Dibujo |
| Cafetería | Cafetería Cola | cola pendiente |
| Cafetería | Hall | volver (en el enlace: consulta oculta pasa a hartmann_sale) |
| Cafetería Mesa | Cafetería Dibujo | coger la hoja (en el enlace: Dibujo al inventario) |
| Cafetería Mesa | Cafetería Cola | ir a la barra; cola pendiente |
| Cafetería Mesa | Hall | volver (en el enlace: consulta oculta pasa a hartmann_sale) |
| Cafetería Dibujo | Cafetería Cola | ir a la barra; cola pendiente |
| Cafetería Dibujo | _frag/comun/dibujo | siempre: la descripción del dibujo, común con el cap. 4 (T-196) |
| Cafetería Dibujo | Hall | volver (en el enlace: consulta oculta pasa a hartmann_sale) |
| Cafetería Cola | Cafetería Mesa | acercarse a la mesa; sin el Dibujo |
| Cafetería Cola | Hall | volver (en el enlace: consulta oculta pasa a hartmann_sale) |
| Biblioteca | Biblioteca Pasillos | acertijo sin_encontrar |
| Biblioteca | Hall | volver (en el enlace: consulta oculta pasa a hartmann_sale) |
| Biblioteca Pasillos | Hall | volver (en el enlace: consulta oculta pasa a hartmann_sale) |
| Escalera | _frag/cap3/escalera/plan | cheshire_hall esperando (viene de Inicio) |
| Escalera | _frag/cap3/escalera/susto | cheshire_hall no o se_fue (con la línea de la 207 si cheshire_207 es vista) |
| Escalera | _frag/cordura/cambiar | susto, primera visita (−1) |
| Escalera | _frag/cap3/escalera/patio | siempre (D-09) |
| Escalera | _frag/cap3/cheshire/acertijo | acertijo encontrado y sin la Llave en el inventario (en el enlace de preguntar; pasa a preguntado) |
| Escalera | _frag/afinidad/cambiar | en el enlace del acertijo (+5) |
| Escalera | Hall | volver |
| Sala de Consulta | Consulta Escritorio | revisar el escritorio |
| Sala de Consulta | Consulta Archivador | revisar el archivador |
| Sala de Consulta | Hall | volver |
| Consulta Escritorio | Consulta Archivador | revisar el archivador |
| Consulta Escritorio | Hall | volver (sin vuelta de sala) |
| Consulta Archivador | _frag/verdad/enlace_abrir | siempre (en el cap. 3 hay siempre fragmento 1) |
| Consulta Archivador | Expediente | enlace del lector (_destino) |
| Consulta Archivador | Consulta Escritorio | revisar el escritorio |
| Consulta Archivador | Hall | volver (sin vuelta de sala) |
| Expediente | _frag/verdad/pagina | siempre |
| Expediente | _frag/verdad/navegacion | siempre |
| Expediente | _frag/verdad/completar | en el enlace de cerrar |
| Expediente | Expediente Completo | cerrar con la lectura completa (en el enlace: consulta cerrada, afinidad −5) |
| Expediente | Expediente Incompleto | cerrar antes de la última página |
| Expediente | _frag/afinidad/cambiar | en el enlace de cerrar, si completo (−5) |
| Expediente Incompleto | _frag/verdad/enlace_abrir | volver a abrirlo (empieza en la página 1) |
| Expediente Incompleto | Expediente | enlace del lector (_destino) |
| Expediente Incompleto | Consulta Escritorio | revisar el escritorio |
| Expediente Incompleto | Hall | volver (sin vuelta de sala) |
| Expediente Completo | _frag/verdad/reaccion | siempre (V-4) |
| Expediente Completo | _frag/cap3/marta/opciones | siempre (Marta aparece) |
| _frag/cap3/marta/opciones | Marta Huida | esquivar con esquive disponible (pasa a gastado) |
| _frag/cap3/marta/opciones | Marta Atrapada | esquivar con esquive gastado (D-14); cordura −1 |
| _frag/cap3/marta/opciones | Marta Defensa | con el Cuchillo y cuchillo guardado (pasa a usado); afinidad +10 |
| _frag/cap3/marta/opciones | Marta Desarme | con el Cuchillo y cuchillo usado (pasa a perdido; sale del inventario); afinidad +10; cordura −1 |
| _frag/cap3/marta/opciones | _frag/cordura/cambiar | en los enlaces que acaban en la 207 (−1) |
| _frag/cap3/marta/opciones | _frag/afinidad/cambiar | en los enlaces del cuchillo (+10) |
| Marta Huida | Hall | siempre |
| Marta Defensa | Hall | siempre |
| Marta Atrapada | Habitación 207 | siempre |
| Marta Desarme | Habitación 207 | siempre |
| Habitación 207 | 207 Cama | siempre |
| Habitación 207 | 207 Escritorio | siempre |
| Habitación 207 | 207 Baño | siempre (en el enlace: cordura +1, cada visita) |
| Habitación 207 | _frag/cordura/cambiar | en el enlace del baño (+1) |
| 207 Cama | 207 Escritorio | inspeccionar el escritorio (en el enlace: habitacion_207 explorada) |
| 207 Cama | 207 Baño | ir al baño (en el enlace: habitacion_207 explorada; cordura +1, cada visita) |
| 207 Cama | _frag/cordura/cambiar | en el enlace del baño (+1) |
| 207 Cama | 207 Cheshire | acercarse a la puerta (+10; −10 si escalera visitada) (en el enlace: habitacion_207 explorada) |
| 207 Cama | 207 Ignorar | ignorar a Cheshire (−10) (en el enlace: habitacion_207 explorada) |
| 207 Cama | _frag/afinidad/cambiar | en los enlaces de la puerta |
| 207 Cama | _frag/cap3/207/insiste | habitacion_207 explorada (Cheshire insiste); si no, «¿Estás ahí?» |
| 207 Escritorio | 207 Cama | tumbarse en la cama (en el enlace: habitacion_207 explorada) |
| 207 Escritorio | 207 Baño | ir al baño (en el enlace: habitacion_207 explorada; cordura +1, cada visita) |
| 207 Escritorio | _frag/cordura/cambiar | en el enlace del baño (+1) |
| 207 Escritorio | 207 Cheshire | acercarse a la puerta (+10; −10 si escalera visitada) (en el enlace: habitacion_207 explorada) |
| 207 Escritorio | 207 Ignorar | ignorar a Cheshire (−10) (en el enlace: habitacion_207 explorada) |
| 207 Escritorio | _frag/afinidad/cambiar | en los enlaces de la puerta |
| 207 Escritorio | _frag/cap3/207/insiste | habitacion_207 explorada (Cheshire insiste); si no, «¿Estás ahí?» |
| 207 Baño | 207 Cama | tumbarse en la cama (en el enlace: habitacion_207 explorada) |
| 207 Baño | 207 Escritorio | inspeccionar el escritorio (en el enlace: habitacion_207 explorada) |
| 207 Baño | 207 Cheshire | acercarse a la puerta (+10; −10 si escalera visitada) (en el enlace: habitacion_207 explorada) |
| 207 Baño | 207 Ignorar | ignorar a Cheshire (−10) (en el enlace: habitacion_207 explorada) |
| 207 Baño | _frag/afinidad/cambiar | en los enlaces de la puerta |
| 207 Baño | _frag/cap3/207/insiste | habitacion_207 explorada (Cheshire insiste); si no, «¿Estás ahí?» |
| 207 Ignorar | Hall | siempre (en el enlace: cheshire_207 vista) |
| 207 Cheshire | Hall | siempre (en el enlace: cheshire_207 vista) |
| Patio | Patio Deportista | ayudar al chico (−10) |
| Patio | Patio Cheshire | ir con Cheshire (+10) |
| Patio | _frag/afinidad/cambiar | en los dos enlaces |
| Patio Deportista | Patio Sándwich | con el Sándwich (en el enlace: sale del inventario; deportista sandwich) |
| Patio Deportista | Patio Levantarse | ayudarle a levantarse (en el enlace: deportista levantado) |
| Patio Sándwich | Patio Cheshire | siempre |
| Patio Levantarse | Patio Cheshire | siempre |
| Patio Cheshire | Salida Patio | salir por la valla |
| Salida Patio | _frag/afinidad/cambiar | en el enlace al epílogo (+10) |
| Salida Patio | Epílogo | siempre |
| Epílogo | _frag/codigo/generar | siempre |

## Progreso

- **Hecho (T-002 cerrada el 2026-11-27):**
  - Rama `capitulo-3`.
  - Esquema literal del autor en `diseno/cap3/esquema-autor.md` (T-045, 2026-11-27).
  - Análisis inicial; decisiones del autor G-1…G-4, D-01…D-33, V-1…V-6, S-1 y S-2 (S-3 rechazado).
  - Afinidad (D-26, D-27; T-024, T-025), código de salida (D-25, T-037), código de entrada (D-32, D-33, T-034), Verdad (V-1…V-6, T-027), recepción y espejo (D-28…D-30, T-028), expedientes (D-31, T-030).
  - **2026-11-27:** conflictos C-01…C-16 revisados contra `bible/`: todos canonizados; C-17 nuevo (cómo enseña el epílogo el código), DUDA para diseno-narrativo (T-058).
  - **2026-12-02 (T-061):** C-17 canonizado por T-058 (opción d, M-04 y MUJ-07); ficha `epilogo` al día: el código va en el mismo contenedor que el papel del cap. 2 y la mujer mira a cámara (decisiones del autor).
  - **2026-11-27 (T-047):** «Estado que llega del cap. 2» con los valores reales de `_datos/codigo/cap2`; D-33 y los casos `desconocido` de D-25 al día (solo UNKNOWN). Cambio en el juego: HOPE vio a la mujer **y usó el cuchillo**.
  - **2026-11-27:** objetivo, información que debe aparecer, decisiones de estructura D-34…D-46 (propuestas del rol), piezas comunes, pasajes (50), grafo, transiciones (100) y diferencias con el `.twee`.
  - **2026-11-27:** el autor aprueba el grafo, las tablas y D-34…D-46. Esqueletos de ficha de los 50 pasajes en `diseno/cap3/fichas/` (estado `esqueleto`, `comprobar_ficha.py` sin errores). Las fichas de lo común no van aquí (T-049, T-050, T-052, T-054).
  - **2026-12-02 (T-054):** reacciones de Cheshire al código en `diseno/comun/codigo-reaccion-<r>.md` (cinco esqueletos, comunes); D-32 generalizado (`sobrante` sin contar palabras, pista del nivel 3 válida para cualquier capítulo, sin el papel); «Nuevo código» pasa a variante de reintento de `Recapitulación` (decisiones del autor, DUDA-1…10 a).
  - **2026-12-02 (T-063):** quitadas de D-26 y de C-16 las referencias al rango antiguo de M-08 (T-042 hecha); el rango del cap. 3 vive solo en D-26.
  - **2026-12-02 (T-064):** D-26 deja escrito que el rango asimétrico (−25/+50) es intencionado, con su porqué (M-09); no cambia ningún valor.
  - **2026-12-02 (T-065):** D-02 en presente (T-023 comprobó que las 19 palabras cubren las 19 combinaciones) y aclarado qué son las 20 palabras antiguas.
  - **2026-12-09 (T-079):** `Candado` → `Recepción` («Soltar el candado»); el campo vacío cuenta como fallo (D-38).
  - **2026-12-09 (T-082):** primer y segundo encuentro con Marta en `Recepción Marta` y `Expediente Completo` (D-39).
  - **2026-12-09 (T-083):** los aseos reaccionan también a haber herido a Marta (D-30).
  - **2026-12-09 (T-084):** las subescenas de cafetería, biblioteca y consulta no vuelven a su sala (D-20, D-21, D-44); −7 / +13 transiciones.
  - **2026-12-09 (T-085):** clave `cheshire_207` (D-34) para la línea de la 207 en el susto de la escalera (D-42); se escribe en el enlace de volver al hall de `207 Cheshire` y `207 Ignorar`. Fichas: T-090 (preparacion-pasaje).
  - **2026-12-09 (T-087):** dos textos del archivador, primera visita y siguientes, con `visits` (D-44).
  - **2026-12-09 (T-088):** la 207 deja de ser un mini-hub: `Habitación 207` se ve una vez y cama, escritorio y baño enlazan entre sí y con la puerta (D-24, D-40); fragmento nuevo `_frag/cap3/207/insiste` con su esqueleto de ficha (51 fichas); −6 / +20 transiciones. Fichas: T-091 (preparacion-pasaje).
  - **2026-12-09 (T-089):** puente de la 207 («—¡Espera!») antes del acertijo (D-41).
  - **2026-12-10 (T-092, T-096, T-098):** referencias puestas al día: `_frag/afinidad/cambiar` existe (D-36, «Piezas comunes»), «Falta» tras T-095 y el texto del enlace de la consulta en la nota de S-3.
  - **2026-12-15 (T-138):** el acertijo sobre un papel dentro de `Biblioteca Pasillos` (D-47; decisión del autor); ficha al día. Lo implementa T-139.
  - **2026-12-15:** las citas de los expedientes de `Consulta Escritorio` sobre papel (D-48; decisión del autor); implementado en el mismo commit.
  - **2026-12-16 (T-153):** el acertijo solo se pregunta en la escalera y antes de abrir la vitrina (D-10, D-41; decisión del autor): en la 207 ya está resuelto. Se quitan de `207 Cheshire` el enlace, el puente «—¡Espera!» y sus dos transiciones; el máximo de afinidad sigue en +50. Lo implementa T-154.
  - **2026-12-16 (T-157):** el código de salida pasa al registro posicional (P-003): D-25 reescrito (PALABRA con las 14 palabras de T-032, que el autor mantiene; registro de 14 posiciones con las 4 dimensiones del cap. 2 y, por decisión del autor, `cheshire_hall` y `habitacion_207`); claves nuevas `salida` y `expedientes` en D-34; tablas «Pasajes», C-15 y C-17 al día. Fichas: `epilogo`, `salida-puerta`, `salida-patio`, `consulta-escritorio`, `estado-inicial` y la reacción común `erroneo`. Lo implementan T-158 (arquitectura) y T-159 (implementacion).
  - **2026-12-16 (T-163):** posición 15 del registro, `escalera` (sin_visitar, visitada), por decisión del autor para el cap. 4 (D-25); el registro de 14 queda como versión antigua (longitud 15). Tablas «Pasajes» y ficha del `Epílogo` al día. Lo implantan T-165 (arquitectura) y T-166 (implementacion); canon en T-164.
- **Falta (de otros roles):** la «Narración» de las 51 fichas (T-060, 2026-12-09; T-090 y T-091, 2026-12-10) y su «Narración enriquecida» (T-095, generacion-pasaje, por zonas, 2026-12-10) están hechas, y las seis dudas de diseño de las fichas, resueltas y recogidas en este diseño (T-079…T-089). Falta: que el autor pase las fichas a `aprobada` (T-097, T-101 a T-108 y T-110 a T-112) y la migración a `fuente/` (T-005), tras la que se podrá pasar `python3 tools/comprobar_grafo.py 3`.
- **Pendientes de otros roles que salen del grafo:** ninguno abierto. T-057 (`_frag/afinidad/cambiar`, en `shared/juego/juego.twee`) y T-059 (el lint y `comprobar_grafo.py` ya ven los destinos del menú del hall y el `_destino` del lector de la Verdad) están hechas (2026-12-10).
