#!/usr/bin/env python3
"""Genera la portada (index.html) con la lista de capítulos.
Uso: python3 tools/portada.py <carpeta_publicar>
Lee el título de cada 'Capitulo N/fuente/_historia.twee' y enlaza a capitulo-N/, solo si se ha publicado (existe
<carpeta_publicar>/capitulo-N/: un capítulo a medio migrar no se copia, T-005)."""
import glob, html, os, re, sys

salida = sys.argv[1] if len(sys.argv) > 1 else "publicar"
caps = []
for f in glob.glob("Capitulo */fuente/_historia.twee"):
    n = int(re.search(r"Capitulo (\d+)", f).group(1))
    if not os.path.isdir(os.path.join(salida, f"capitulo-{n}")):
        continue
    t = open(f, encoding="utf8").read().split("\n")
    titulo = next((t[i + 1] for i, l in enumerate(t) if l.startswith(":: StoryTitle")), f"Capítulo {n}").strip()
    nombre = titulo.split(" - ", 1)[1] if " - " in titulo else titulo
    caps.append((n, nombre))
caps.sort()

tarjetas = "\n".join(
    f'    <a class="cap" href="capitulo-{n}/"><span class="num">{n:02d}</span>'
    f'<span class="tit">{html.escape(nombre)}</span><span class="ir">Jugar →</span></a>'
    for n, nombre in caps)

pagina = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Samantha</title>
<meta name="description" content="Novela interactiva de terror psicológico en el Hospital Psiquiátrico Blackwood.">
<style>
  :root {{ --fondo:#07080a; --texto:#e8e4da; --suave:#8d8a82; --acento:#e6e04a; --linea:#23252a; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; min-height:100vh; background:radial-gradient(ellipse at 50% 0%, #15171c 0%, var(--fondo) 60%);
         color:var(--texto); font-family:Georgia,"Times New Roman",serif; display:flex; flex-direction:column; align-items:center; }}
  header {{ text-align:center; padding:12vh 16px 6vh; }}
  h1 {{ font-weight:400; font-size:clamp(2.6rem,9vw,5rem); letter-spacing:.35em; margin:0 0 .4em .35em; }}
  .sub {{ color:var(--suave); font-style:italic; margin:0; }}
  .linea {{ width:48px; height:1px; background:var(--acento); margin:28px auto 0; opacity:.7; }}
  main {{ width:100%; max-width:640px; padding:0 16px 10vh; display:grid; gap:14px; }}
  .cap {{ display:grid; grid-template-columns:auto 1fr auto; align-items:center; gap:18px; padding:20px 22px;
         border:1px solid var(--linea); background:rgba(255,255,255,.02); color:inherit; text-decoration:none;
         transition:border-color .2s, background .2s, transform .2s; }}
  .cap:hover, .cap:focus-visible {{ border-color:var(--acento); background:rgba(230,224,74,.05); transform:translateY(-2px); outline:none; }}
  .num {{ font-size:1.8rem; color:var(--acento); opacity:.85; font-variant-numeric:tabular-nums; }}
  .tit {{ font-size:1.2rem; }}
  .ir {{ color:var(--suave); font-size:.9rem; font-style:italic; }}
  .cap:hover .ir {{ color:var(--acento); }}
  footer {{ color:var(--suave); font-size:.8rem; padding:0 16px 32px; text-align:center; }}
</style>
</head>
<body>
  <header>
    <h1>SAMANTHA</h1>
    <p class="sub">Hospital Psiquiátrico Blackwood</p>
    <div class="linea"></div>
  </header>
  <main>
{tarjetas}
  </main>
  <footer>Novela interactiva de terror psicológico</footer>
</body>
</html>
"""
os.makedirs(salida, exist_ok=True)
open(os.path.join(salida, "index.html"), "w", encoding="utf8").write(pagina)
print("Portada ->", os.path.join(salida, "index.html"), f"({len(caps)} capítulos)")
