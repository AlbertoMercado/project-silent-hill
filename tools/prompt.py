#!/usr/bin/env python3
"""Genera el prompt completo de una tarea, listo para pegar en la IA.

Uso:
  python3 tools/prompt.py <TAREA> [fichero_principal] [--texto fichero_o_texto] [--max N]

Ejemplos:
  python3 tools/prompt.py A2 bible/propuestas/P-001.md
  python3 tools/prompt.py A4 --texto "P-01, P-03"
  python3 tools/prompt.py B1 diseno/cap3/fichas/hall.md --texto notas-hall.txt
  python3 tools/prompt.py C1 diseno/cap3/fichas/hall.md --texto notas-hall.txt
  python3 tools/prompt.py C2 diseno/cap3/fichas/hall.md --texto texto-redactado.txt
  python3 tools/prompt.py --lista                (muestra todas las tareas)

El prompt sale por la salida estándar; el resumen (palabras, tarea, sesión recomendada) por la de errores.
Añade '| clip' (o pbcopy / xclip / clip.exe) para copiarlo al portapapeles.
"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contexto

ROOT = contexto.ROOT
P = os.path.join(ROOT, 'prompts')

def plantillas():
    out = {}
    for f in sorted(glob.glob(os.path.join(P, '*.md'))):
        t = open(f, encoding='utf-8').read()
        meta = contexto.frontmatter(t)
        out[meta.get('tarea')] = (f, meta, contexto.sin_frontmatter(t))
    return out

def valor(a, flag):
    return a[a.index(flag) + 1] if flag in a else None

def texto_o_fichero(v):
    if not v:
        return '(sin texto adicional)'
    return open(v, encoding='utf-8').read().strip() if os.path.exists(v) else v

def main():
    a = sys.argv[1:]
    pl = plantillas()
    if not a or a[0] in ('-h', '--help'):
        sys.exit(__doc__)
    if '--lista' in a:
        for k, (f, m, _) in pl.items():
            print(f"{k}  {m.get('nombre')}\n     entrada: {m.get('entrada')}\n     sesión:  {m.get('sesion')}\n")
        return
    tarea = a[0].upper()
    if tarea not in pl:
        sys.exit(f'Tarea desconocida: {tarea}. Usa --lista para ver las disponibles.')
    _, meta, cuerpo = pl[tarea]
    principal = a[1] if len(a) > 1 and not a[1].startswith('--') else None
    entrada = open(principal, encoding='utf-8').read().strip() if principal else '(sin fichero principal)'
    maximo = int(valor(a, '--max')) if valor(a, '--max') else None
    paq, n, om = contexto.paquete(entrada, meta.get('contexto', 'escena'), maximo)
    prompt = (cuerpo.replace('{{CONTEXTO}}', paq)
                    .replace('{{ENTRADA}}', contexto.sin_frontmatter(entrada) if principal else entrada)
                    .replace('{{TEXTO}}', texto_o_fichero(valor(a, '--texto'))))
    print(prompt)
    total = len(prompt.split())
    print(f"[{tarea}] {meta.get('nombre')}  ·  {total} palabras (contexto {n})"
          + (f"  ·  omitido por longitud: {', '.join(om)}" if om else '')
          + f"\n[{tarea}] sesión recomendada: {meta.get('sesion')}", file=sys.stderr)

if __name__ == '__main__':
    main()
