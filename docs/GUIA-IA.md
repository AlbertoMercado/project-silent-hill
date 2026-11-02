# Guía de trabajo con la IA

> **El flujo completo, con tareas y puertas de revisión, está en `docs/FLUJO-DE-TRABAJO.md`.** Esta guía explica los principios y la preparación del entorno; las plantillas de petición de la sección 4 son la versión corta de `prompts/` (usa `tools/prompt.py` para generarlas con el contexto ya puesto).

Objetivo: que la IA te ayude a redactar y a programar **sin inventar** y **sin perder contexto**, dándole siempre lo mismo: un paquete pequeño y ordenado sacado de la Biblia.

## 1. Principios
1. **La IA no recuerda tu historia; la lee.** Todo lo que debe saber está en `bible/` y se le entrega en cada tarea.
2. **Contexto pequeño y fijo > contexto enorme.** Un paquete de 1.000-1.800 palabras rinde mejor que pegar capítulos enteros.
3. **Una tarea por petición.** Redactar, revisar continuidad y escribir Harlowe son tres peticiones distintas.
4. **Toda salida lleva sus costuras visibles:** `TEXTO`, `AÑADIDOS` (lo nuevo que ha puesto) y `DUDAS` (lo que no sabía). Lo que no está en la ficha ni en el canon va a DUDAS, no al texto.
5. **La IA propone, tú decides.** Ni la Biblia ni el código se aceptan sin revisión.

## 2. Preparar el entorno (una sola vez)

**A. Para redactar (Gemini, Claude u otra IA de chat)**
- Crea un espacio persistente: un *Gem* en Gemini o un *Project* en Claude.
- Instrucciones del espacio: pega el contenido de `bible/contexto-minimo.md` y `bible/estilo.md`. Así toda conversación empieza ya con lo esencial.
- Archivos del espacio (si la herramienta los admite): `bible/mundo.md` y los `capitulos/capN-resumen.md`. **No** subas los `.twee` completos: son largos y llenos de código que distrae.
- Si hay cambios en esos ficheros, actualízalos en el espacio. Regla: *el espacio solo contiene lo que ya es canon*.

**B. Para el código y el repositorio (Claude Code o una IA con acceso al repo)**
- Basta con abrir el repo: `AGENTS.md` (y `CLAUDE.md`, que lo importa) le da las reglas de Harlowe y de estructura automáticamente.
- Deja que ejecute `tools/lint_twee.py` y `tools/build.sh` por sí misma antes de dar algo por terminado.

**C. Un paquete por tarea (lo que usarás el 90% del tiempo)**
```
python3 tools/contexto.py bible/pasajes/mi-ficha.md --tarea enriquecer
```
Imprime el paquete (contexto mínimo + estilo + canon de los personajes y lugares de la ficha + la ficha). Lo copias y lo pegas al principio de la petición. Si la ficha cita personajes/lugares nuevos, el paquete se amplía solo; si pasa del presupuesto (`--max`), recorta lo menos importante y te avisa.

## 3. El ciclo para cada pasaje
1. Escribe tu **narrativa en bruto** (en Docs, notas, donde quieras).
2. Crea la **ficha** (`bible/pasajes/_plantilla.md`): objetivo, hechos obligatorios, prohibido, tono, estado que lee/escribe. La ficha es lo que impide que la IA invente.
3. Genera el paquete y lanza la tarea **T1** (abajo).
4. Revisa con la **checklist** (sección 5), pasa el texto a `Capitulo N/fuente/...twee`.
5. Si la IA ha propuesto canon nuevo (DUDAS/AÑADIDOS que quieres conservar), lo mueves a la Biblia con un commit `canon: ...`.
6. `tools/build.sh N`, `python3 tools/test_recorridos.py N` (ver `docs/TESTS.md`), juega el pasaje, commit.

## 4. Plantillas de petición (copia, pega y rellena)

### T1 · Enriquecer la redacción de un pasaje
```
[PEGA EL PAQUETE DE CONTEXTO]

TAREA: Reescribe el texto del pasaje para hacerlo más inmersivo y sensorial.
TEXTO ORIGINAL:
<<<
[tu texto]
>>>

REGLAS:
- Conserva todos los hechos obligatorios y el orden de los eventos. No cambies diálogos salvo ortografía.
- No introduzcas personajes, objetos ni información del pasado que no estén en la ficha o el canon.
- Detalles sensoriales nuevos: solo neutros (luz, textura, temperatura, sonido ambiente, olor) y coherentes con el canon.
- Longitud: ±20% del original. Mantén el markup de Twee/Harlowe tal cual.
SALIDA, en este orden:
1) TEXTO (listo para pegar).
2) AÑADIDOS: lista de cada detalle nuevo que has puesto, uno por línea.
3) DUDAS: cualquier cosa en la que hayas tenido que suponer algo.
```

### T2 · Revisión de continuidad (contra el canon)
```
[PEGA EL PAQUETE]  +  [PEGA EL TEXTO FINAL DEL PASAJE]
TAREA: Revisa el texto contra el canon y la guía de estilo. No lo reescribas.
SALIDA: tabla con columnas [Frase del texto | Hecho del canon (id) | Problema | Sugerencia mínima].
Incluye también erratas y cambios de tiempo verbal. Si no hay problemas, dilo.
```

### T3 · Extraer canon de texto ya escrito (alimentar la Biblia)
```
[PEGA contexto-minimo.md]  +  [PEGA 1-3 pasajes]
TAREA: Extrae hechos verificables sobre personajes y lugares. Una línea por hecho, sin interpretar.
SALIDA: lista con formato "- ID-NN Hecho (pasaje de origen)", marcando [PROPUESTO]. Añade una sección CONTRADICCIONES con los hechos que choquen con el contexto mínimo o entre sí.
```

### T4 · Implementar un pasaje en Harlowe 3.3.9
```
[PEGA EL PAQUETE con --tarea harlowe]
TAREA: Escribe el pasaje Twee3 a partir de la ficha y del texto final.
REGLAS: Cumple las "Reglas de Harlowe" del paquete. Si no estás seguro de que un macro exista en Harlowe 3.3.9, dilo en lugar de inventarlo. Un pasaje, sin copiar otros. Incluye al principio el comentario <!-- lee: ... | escribe: ... -->.
SALIDA: 1) El pasaje (o pasajes si hay fragmentos) en bloque de código Twee. 2) Lista de variables nuevas que requieren declarar en el estado. 3) Qué probar en el juego (3-5 casos).
```

### T5 · Depurar un error de Harlowe
```
Harlowe 3.3.9, Tweego. Reglas del proyecto: [pega la sección "Reglas de Harlowe" de AGENTS.md].
PASAJE QUE FALLA:
[código]
QUÉ DEBERÍA PASAR: ...
QUÉ PASA (mensaje de error exacto o descripción): ...
ESTADO ANTES DE ENTRAR (valores de las variables): ...
Explica la causa en 2-3 frases y propón la corrección mínima. Si hay más de una causa posible, ordénalas por probabilidad y dime cómo comprobar cada una.
```
Pegar siempre el pasaje **entero** y el estado previo: la mayoría de errores de Harlowe son de estado, no de sintaxis.

### T6 · Variantes según estado
```
[PEGA EL PAQUETE con --tarea harlowe] + [TEXTO BASE]
TAREA: Escribe las variantes del pasaje para estos estados: [lista].
Solo cambia lo que el estado justifica (ej.: cuchillo=usado → sangre en la hoja). Devuelve cada variante como fragmento `_frag/...` y un único pasaje que las incluye con (if:).
```

## 5. Checklist de revisión (después de cada salida de la IA)
- [ ] ¿Aparece algo en AÑADIDOS que contradiga el canon o la ficha? Fuera.
- [ ] ¿Se han conservado todos los *hechos obligatorios* y el orden de los eventos?
- [ ] ¿Algún dato nuevo sobre el pasado de Sam, Cheshire, Hartmann o Marta? Fuera, salvo que lo confirmes tú.
- [ ] ¿Tiempo verbal y voz iguales que el resto del capítulo?
- [ ] ¿Markup intacto (`(text-colour:...)`, `[[enlaces|destino]]`, `//cursiva//`)?
- [ ] En código: ¿lint sin errores y build compilando? ¿Se ha jugado el pasaje con distintos estados?

## 6. Qué IA para qué
| Tarea | Recomendada | Por qué |
|---|---|---|
| T1 redacción | La que prefieras (Gemini como ahora) | Con ficha + paquete, cualquiera funciona; lo que cuenta es la salida estructurada |
| T2, T3 continuidad y canon | Una distinta de la que redactó | Evita que revise con sus propias manías |
| T4-T6 código | Claude Code o una IA con acceso al repo | Puede ejecutar el lint y el build y comprobarse |

## 7. Errores típicos y cómo evitarlos
- **"La IA inventó un detalle"** → no estaba en la ficha y no pediste AÑADIDOS. Pide siempre la lista.
- **"Se olvida del estilo a mitad de capítulo"** → trabaja pasaje a pasaje con paquete nuevo; no alargues la conversación.
- **"Escribe Harlowe que no funciona"** → no le diste la versión ni las reglas; usa `--tarea harlowe`.
- **"Contradice lo que escribimos antes"** → el canon no estaba en la Biblia. Extráelo con T3 y confírmalo.
