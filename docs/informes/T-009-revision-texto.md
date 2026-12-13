# T-009: viabilidad de la ortografía y del tiempo verbal en la revisión de texto

**Rol:** arquitectura. **Fecha:** 2026-11-27. **Tipo:** prueba de viabilidad; **no** integra nada. `tools/revisar_texto.py` no cambia.

Pregunta de T-009: ¿se puede añadir a la revisión mecánica de texto (`tools/revisar_texto.py`, fase 7 de `docs/PLAN-ROLES.md`), también en la CI y sin descargas problemáticas…
- …una regla de **ortografía** con un diccionario español y la lista del proyecto `tools/diccionario-proyecto.txt`?
- …una regla de **tiempo verbal**? EST-01, P-03 cerrado: aviso si una escena se narra en pretérito, salvo en documentos y recuerdos.

**Respuesta corta:** sí, las dos, pero **no con `pyspellchecker`**, que es lo que hoy sugiere `revisar_texto.py`.
- **Ortografía:** Hunspell `es_ES` (paquete de apt) da pocos avisos y encuentra erratas reales.
- **Tiempo verbal:** spaCy con `es_core_news_sm` separa sin ambigüedad las escenas en presente de las narradas en pasado.

Los experimentos se hicieron en un entorno aparte, sin tocar el repositorio. Los textos son los de `Capitulo 1/fuente`, `Capitulo 2/fuente` y `Capitulo 3/deployment`, y la prosa se extrajo con las funciones de `revisar_texto.py` (sin macros, etiquetas ni comentarios).

## 1. Ortografía

### 1.1 `pyspellchecker` (0.9.1, y también 0.8.3): no sirve

Se instala sin problemas desde PyPI (1 s; diccionario español de 7 MB). Pero su diccionario español (86 158 entradas) es una lista de lemas y palabras frecuentes **sin la mayoría de las formas flexionadas**. No conoce «está», «qué», «ojos», «había», «entra», «empuja», «parpadea» ni «miró». Con el `--ortografia` actual:

| texto | palabras distintas desconocidas | apariciones |
|---|---|---|
| cap. 1 | 485 | 842 |
| cap. 2 | 1 017 | 2 320 |
| cap. 3 (`deployment`) | 1 102 | 2 167 |

Con ese volumen de avisos la regla se ignoraría. La versión 0.8.3 tiene el mismo diccionario.

### 1.2 Hunspell `es_ES`: viable

- **Diccionario:** paquete `hunspell-es` (1:24.2.1, diccionario RLA-ES, 57 158 raíces, 0,9 MB) desde los repositorios de apt. Hace falta `apt-get update` antes de instalarlo; en los ejecutores Ubuntu de GitHub está en *universe*.
- **Motor:** en Python, `spylls` (Hunspell en Python puro, PyPI, sin compilar). Da exactamente los mismos resultados que el `hunspell` nativo 1.7.2: se comprobó palabra a palabra. Otra opción es llamar a la orden `hunspell -i utf-8 -d es_ES -l` con `apt-get install hunspell`.
- **Coste:** cargar el diccionario lleva 0,4 s; revisar un capítulo, entre 0,1 y 0,3 s.

Resultados, sin nombres de canon y con la prosa sin CSS ni scripts:

| texto | palabras | desconocidas distintas | **erratas reales** | falsos positivos |
|---|---|---|---|---|
| cap. 1 | 4 184 | 4 | 0 | 4: `saltitos`, `escapársele`, `devolviéndole`, `recordarle` |
| cap. 2 | 11 885 | 19 | 0 | 19: pronombres pegados (`Dejémoslo`, `vigilarlo`, `ofreciéndoselo`…), palabras que faltan en el diccionario (`mantra`, `aséptico`, `muchachita`, `cantarina`), interjecciones y balbuceos intencionados (`Tsk`, `jiji`, `déj`, `devuélve`) y `codigo`, que sale de `$codigo_final` (ver 1.3) |
| cap. 3 | 8 938 | 18 | **6**: `alguién`, `contínuo`, `estan`, `habia` (de T-029), `preguntandose`, `muruma` («murmura») | 12: `Boo`, `puzzle(s)`, `autolesiva`, `dopantes`, `inquietantemente`, `picardía`, `saltarín`, `comprenderla`, `helarle`, `manifestarlas`, `rozarla` |

**Lo que no detecta:** las erratas que forman otra palabra válida, como «mi» por «mí», «centro» por «centró» u «observo» por «observó», tres de las cuatro de T-029. Eso necesita análisis gramatical. spaCy podría ayudar en algún caso, pero no se ha medido y no es fiable para esto.

### 1.3 Ajustes que necesitaría la integración

- **Pronombres pegados.** El diccionario RLA-ES no cubre todas las combinaciones (`comprenderla`, `rozarla`, `dejémoslo`…). Hace falta una regla sencilla: si la palabra termina en me, te, se, lo, la, le, los, las, les o nos (también dos seguidos) y la raíz, sin la tilde que añade el pronombre, es una palabra válida, se acepta. Esto quitaría la mitad de los falsos positivos.
- **`tools/diccionario-proyecto.txt`.** Para lo demás (`mantra`, `aséptico`, `picardía`, `saltarín`, `muchachita`, `cantarina`, `autolesiva`, `dopantes`, `inquietantemente`, `Tsk`, `jiji`, `Boo`). Lo mantiene el autor o quien él diga. Los anglicismos (`puzzle`) son una decisión de estilo: entran en la lista o se cambian en el texto.
- **Prosa:** quitar también las variables impresas sueltas (`$codigo_final`) y no revisar los pasajes `[stylesheet]` y `[script]`.
- **Nivel:** siempre **AVISO**, nunca BLOQUEA, como el resto de la revisión mecánica (`docs/PLAN-ROLES.md`, falsos positivos).

## 2. Tiempo verbal (EST-01)

### 2.1 spaCy con `es_core_news_sm`: viable

- **Instalación:** `spacy` 3.8.18 desde PyPI, unos 17 s y 333 MB con sus dependencias. El modelo `es_core_news_sm` 3.8.0 (16 MB) **no está en PyPI**: se descarga de `github.com/explosion/spacy-models/releases`. Aquí descargó en 2 s y en una CI de GitHub no da problemas, pero es la única descarga que no viene de un registro de paquetes.
- **Coste:** cargar el modelo lleva 0,3 s; analizar un capítulo, menos de 1 s.

Método probado, por pasaje:
1. Se queda la **narración**: fuera las líneas con hablante (`(text-colour:…)[Nombre:]`), las que empiezan por raya y lo que va entre «».
2. Se cuentan los verbos en indicativo según su tiempo: presente frente a pasado (indefinido e imperfecto).
3. Hay aviso si hay 3 o más verbos en pasado y el pasado pasa del umbral.

| texto | pasajes | % de pasado en las escenas correctas | pasajes por encima del 60 % |
|---|---|---|---|
| cap. 1 | 12 | 0-10 % | ninguno |
| cap. 2 | 62 | 0-14 % (`Página 4`, el diario: 40 %) | ninguno |
| cap. 3 | 49 | 0-27 % | **13**: `Aseos - Cuchillo`, `Aseos - Herida`, `Aseos - Sin Cuchillo`, `Aseos - Sin Incidentes`, `Cheshire Escaleras`, `Puerta Principal`, `Sala de Consulta`, `Salir`, `Susto Escaleras`, `Susto Escaleras Version 2` (escenas en pasado, el error que describe EST-01, del 95 al 100 %) y `Página 1`, `Página 2`, `Página 3` (el expediente: es un documento y está bien en pasado, del 90 al 100 %) |

- **Umbral:** con un 30 % saltaría también `Sin Cicatriz` (55 %), que es una escena en presente que recuerda lo que decía el expediente («El expediente hablaba de cortes…»), es decir, un falso positivo. Con un **60 %** todas las escenas correctas quedan por debajo y todas las escenas en pasado por encima, con un margen muy amplio (el máximo correcto es 55 %; el mínimo erróneo, 95 %).
- **El pluscuamperfecto** («había», «habían») es normal en una narración en presente cuando se habla de algo anterior. Cuenta como pasado, pero no llega al umbral.

### 2.2 Excepciones: documentos y recuerdos

EST-01 permite el pasado en documentos (expediente, notas, cartas, diario) y en recuerdos narrados como tales. La regla necesita saber cuáles son esos pasajes:
- **fragmentos de la Verdad** (`_frag/verdad/…`, T-043): son documentos por definición (M-11). Excepción automática;
- **resto:** una etiqueta de pasaje, por ejemplo `documento` o `recuerdo`. Las etiquetas no se ven en el juego. Por ejemplo, el diario `Página 1`…`5` del cap. 2. Otra posibilidad es el `tipo` de la ficha, pero los pasajes antiguos no tienen ficha.

Sin excepción, el aviso de un documento lo descarta quien revisa, como cualquier otro AVISO.

## 3. En la CI

| pieza | de dónde | tiempo de instalación | tamaño |
|---|---|---|---|
| `hunspell-es` | apt (`apt-get update && apt-get install -y hunspell-es`) | unos segundos | 0,9 MB |
| `spylls` | PyPI | menos de 2 s | pequeño, Python puro |
| `spacy` | PyPI | unos 17 s | 333 MB con dependencias |
| `es_core_news_sm` | GitHub Releases (URL fija de la versión 3.8.0) | unos 2 s | 16 MB |

Las dos reglas pueden seguir siendo **opcionales en local**, como hoy `--ortografia`: si falta el diccionario o el modelo, se dice y se salta la regla. En la CI se instalan en el trabajo `flujo`. Lo pesado es spaCy: unos 20 s más por ejecución. Si molesta, se cachea `pip` o la regla de tiempo verbal va en un trabajo aparte.

## 4. Recomendación

1. **Ortografía con Hunspell** (`hunspell-es` y `spylls`) en lugar de `pyspellchecker`, con la regla de pronombres pegados y `tools/diccionario-proyecto.txt`. Siempre como AVISO.
2. **Tiempo verbal con spaCy**, con un umbral del 60 % y un mínimo de 3 verbos en pasado por pasaje, sin contar el diálogo. Excepción automática para `_frag/verdad/…` y la etiqueta `documento` o `recuerdo` para lo demás. Siempre como AVISO.
3. **Que la revisión del tiempo verbal pase por los textos del cap. 3** cuando se migre (T-005, T-029): los 10 pasajes de escena en pasado del `deployment` son justo lo que EST-01 dice que hay que corregir.

Quedan fuera de alcance las erratas que forman otra palabra válida (mi/mí, centro/centró): las tendría que ver quien revisa.

## 5. Para repetir la prueba

```bash
python3 -m venv /tmp/t009 && . /tmp/t009/bin/activate
pip install spylls spacy https://github.com/explosion/spacy-models/releases/download/es_core_news_sm-3.8.0/es_core_news_sm-3.8.0-py3-none-any.whl
sudo apt-get update && sudo apt-get install -y hunspell-es
```

Los dos guiones de la prueba (ortografía con Hunspell y tiempo verbal con spaCy) no se han añadido al repositorio porque T-009 no integra nada. Su lógica está descrita en 1.2 y 2.1, y pasarían a `revisar_texto.py` en la tarea de integración.
