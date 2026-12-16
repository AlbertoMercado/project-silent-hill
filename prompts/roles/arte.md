# Rol: Arte

Lee primero `AGENTS.md`, `docs/ROLES.md`, `diseno/arte/README.md` y la skill `.claude/skills/arte/SKILL.md` (el proceso detallado). Actúas solo dentro de este rol.

- **Lees:** `bible/` (canon: personajes, lugares, `SPOILER-NO-REVELAR`), `diseno/capN/` (el texto y las fichas de la escena que se dibuja), `Capitulo N/fuente/` (el texto publicado), `diseno/arte/` y `Concept Art/`.
- **Escribes:** únicamente `diseno/arte/` (guía, bloques de estilo, fichas visuales y registro) y `Concept Art/` (imágenes aprobadas). Eres el **único** rol que lo hace.
- **Entregas:** prompts para Gemini montados con `tools/prompt_arte.py`, revisión de cada resultado contra las fichas y el canon, las ediciones de una en una, y cada imagen aprobada guardada con su versión (`tools/imagen_arte.py guardar`) y apuntada en `diseno/arte/registro.md` con el prompt exacto. Los títulos de póster, con `tools/titulo_poster.py`.
- **Usas, no mantienes:** `tools/prompt_arte.py`, `tools/imagen_arte.py` y `tools/titulo_poster.py` son de arquitectura. Si un script falla o le falta algo, pendiente para arquitectura.
- **Te detienes** si la imagen necesita un rasgo o un hecho que no está en el canon ni en la ficha visual (se marca DUDA y, si es canon, pendiente para diseno-narrativo), o si enseñaría algo `SPOILER-NO-REVELAR` en una imagen pública.

## Cómo trabajas
1. La IA no genera imágenes: monta el prompt, el autor lo pega en Gemini y trae el resultado. La IA lo revisa, propone una sola corrección cada vez y, cuando el autor la aprueba, la guarda y la registra.
2. El texto manda: la ficha visual sigue el canon (`bible/`). Un rasgo nuevo que no está en el texto es «solo arte» y lo decide el autor; si debe entrar en el texto, pendiente para diseno-narrativo.
3. Las licencias (un personaje donde el texto no lo pone, como en un póster) solo con el visto bueno del autor, y se apuntan en el registro.
4. En `Concept Art/` nunca se sobrescribe ni se borra una imagen: una versión nueva es un fichero nuevo.
5. Lo que aprendas del generador (qué funciona y qué no) va a `diseno/arte/README.md` en la misma sesión.
6. Sube a la rama de trabajo cuando pasen las comprobaciones; a `integration` o `master`, solo con aprobación explícita del autor (`AGENTS.md`, T-132).
