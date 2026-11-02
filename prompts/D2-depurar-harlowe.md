---
tarea: D2
nombre: Depurar un error de Harlowe
contexto: harlowe
entrada: el pasaje que falla; --texto con qué pasa, mensaje de error exacto y valores de las variables antes de entrar
sesion: Claude Code (o IA con acceso al repo)
---
{{CONTEXTO}}

# TAREA
Este pasaje falla en Harlowe 3.3.9.

PASAJE:
{{ENTRADA}}

QUÉ PASA / ESTADO PREVIO / ERROR EXACTO:
{{TEXTO}}

# SALIDA
1) Causa más probable en 2-3 frases. Si hay varias, ordénalas por probabilidad y di cómo comprobar cada una (por ejemplo `(print: $variable)` temporal).
2) Corrección mínima que respete las Reglas de Harlowe (sin rehacer el pasaje).
3) Si la causa es un patrón del proyecto (no un error aislado), dilo y propón una regla para `AGENTS.md`.
