# Plan: roles de trabajo y flujo narrativo

Rama: `arquitectura/roles-y-flujo` (creada desde `integration`). Este plan lo ejecutan **sesiones de Arquitectura**, una por fase. Ninguna fase cambia contenido narrativo: solo crea estructura, documentos y herramientas, o **mueve** ficheros sin alterar su texto.

## Reglas de ejecución
1. Una fase = una sesión = uno o varios commits **locales**. Nada se sube a git sin aprobación explícita del autor.
2. Al terminar cada fase se enseña `git diff` y se pasan las comprobaciones de su criterio de aceptación.
3. Antes de mover ficheros: guardar el texto narrativo normalizado; después, comprobar que es idéntico.
4. Los capítulos 1 y 2 deben seguir pasando `lint`, `build` y `tools/test_recorridos.py`. El capítulo 3 no se toca hasta que exista su diseño.
5. Lo que una fase detecte fuera de su alcance se anota como pendiente; no se arregla.

## Decisiones ya tomadas
- Seis roles: Arquitectura, Diseño narrativo, Diseño de capítulos, Preparación de pasaje, Generación de pasaje, Implementación. *(Después se añadió un séptimo, Arte, para las imágenes: T-148, 2026-12-16.)*
- Solo Diseño narrativo escribe en `bible/` (canon). El diseño de capítulos y las fichas viven aparte (producción).
- La narración base del pasaje la escribe siempre el autor; la IA nunca la inventa. Sin `narración` la ficha no avanza.
- El autor revisa `narración enriquecida`, con una revisión mecánica previa (ortografía, tiempo verbal, formato, estilo).
- Correcciones de pasajes ya publicados: las hace Implementación, siempre mediante un pendiente.
- Estados de ficha: esqueleto → preparada → enriquecida → aprobada (autor) → implementada → verificada.

## Decisiones cerradas el 2026-11-02
- **A. Registro de pendientes.** `bible/pendientes.md` (P-01…P-06, dudas de canon) **no se mueve**. Se crea aparte `pendientes.md` en la raíz para tareas entre roles (T-001, T-002…), que puede enlazar a los P-xx. La primera tarea registrada es **T-001: revisar el canon** (rol: Diseño narrativo).
- **B. Carpeta de producción.** `diseno/capN/` con `diseno.md` y `fichas/` (no `capitulos/`, para no confundirla con `Capitulo N/`).

## Fases
| Fase | Qué se hace | Criterio de aceptación |
|---|---|---|
| **1. Contratos y registro** *(hecha)* | `docs/ROLES.md` (contratos, mapa carpeta→rol, estados de ficha, prioridad por dependencias). `prompts/roles/<rol>.md`, uno por rol, cortos. `pendientes.md` raíz con formato (id, rol responsable, bloquea a, estado). Reglas en `AGENTS.md` | Cada rol tiene qué lee, qué escribe, qué entrega y cuándo se detiene. Una sesión nueva puede abrirse con una línea: "Rol: X. Tarea: Y" |
| **2. Mover las fichas** *(hecha)* | `bible/pasajes/` → `diseno/` (plantilla y ejemplo). Actualizar rutas en `tools/contexto.py`, `tools/prompt.py`, `prompts/`, `docs/` y `bible/README.md` | `tools/comprobar_contenido.py` (nuevo) demuestra texto narrativo idéntico antes y después. Los prompts siguen generándose |
| **3. Plantilla de ficha** *(hecha)* | Campos: id, capítulo, estado, `narración`, `narración enriquecida`, personajes, lugares, estado que lee/escribe, enlaces de salida, variantes, AÑADIDOS, DUDAS. `tools/comprobar_ficha.py` | Una ficha sin `narración` no puede pasar a "preparada"; sin `narración enriquecida` aprobada no puede pasar a "implementada" |
| **4. Comprobación de rol** *(hecha)* | `docs/roles.json` (rol → rutas permitidas) y `tools/comprobar_rol.py <rol>` sobre el `git diff` | Falla si un rol toca rutas ajenas. Probado con casos de prueba (cambio válido y cambio ajeno) |
| **5. Triaje de pendientes** *(hecha)* | `tools/pendientes.py`: lista priorizada (dependencias: canon → capítulo → ficha → redacción → implementación; test roto primero) | Imprime la lista y recomienda el primero sin usar IA |
| **6. Diseño de capítulo** *(hecha)* | Plantilla `diseno.md` con grafo en Mermaid y tabla "de → a / condición". `tools/comprobar_grafo.py`: compara diseño y enlaces de `fuente/`. Generar el diseño de los capítulos 1 y 2 a partir del código como prueba | El grafo generado coincide con los enlaces reales de los caps 1 y 2 |
| **7. Revisión mecánica de texto** *(hecha: reglas sin diccionario; ortografía con Hunspell y tiempo verbal con spaCy desde T-056, viabilidad en T-009)* | *Prueba de viabilidad primero* (diccionario español y analizador gramatical sin descargas problemáticas, también en CI). Después `tools/revisar_texto.py` con informe en semáforo: ortografía, tiempo verbal fuera de diálogos, formato de diálogo, markup de Harlowe, palabras comodín, nombres de canon | Probado sobre texto de los caps 1 y 2: los avisos son útiles y los falsos positivos manejables. La regla de tiempo verbal depende de resolver el pendiente P-03 |
| **8. Ficha frente a pasaje y CI** *(hecha)* | `tools/comprobar_pasaje.py`: el texto implementado coincide con `narración enriquecida`. Integrar en CI las comprobaciones 3-6 y 8 | La CI las ejecuta y falla ante una desviación |

## Orden y dependencias
1 → 2 → 3 → (4, 5, 6 en cualquier orden) → 7 → 8. Imprescindible para empezar a trabajar: fases 1 a 3. Las fases 4 a 8 hacen el sistema comprobable por máquina y pueden hacerse después, sin bloquear al autor.

## Primeros usos previstos
- Sesión de **Diseño narrativo**: cerrar dudas de canon (P-01…P-06 y hechos propuestos) empezando por las que afectan al capítulo 3.
- Sesión de **Diseño de capítulos** (capítulo 3): grafo y esqueletos de ficha, a partir del `.twee` real de `integration`.
- Después, migrar el capítulo 3 a `fuente/` (tarea de Arquitectura) siguiendo ese grafo.

## Riesgos
- *Exceso de burocracia para cambios pequeños:* si el autor ya sabe qué quiere, se salta el triaje.
- *Falsos positivos de la revisión mecánica:* son avisos, nunca bloqueos automáticos (salvo markup roto).
- *Rutas rotas tras mover ficheros:* mitigado por la comprobación de contenido y por regenerar un prompt de cada tipo como prueba.
- *Desfase entre ficha y código:* mitigado por la fase 8.
