#!/usr/bin/env python3
"""Test de recorridos: juega el HTML con un navegador, explora TODAS las pantallas
alcanzables y compara con un "dorado" (grafo de pantallas aprobado).

Uso:
  python3 tools/test_recorridos.py N                 # compara Capitulo N/build/index.html (o --html) con el dorado
  python3 tools/test_recorridos.py N --actualizar    # graba el dorado (tras revisar las diferencias)
  python3 tools/test_recorridos.py N --html ruta.html [--dorado ruta.json] [--procesos 2]

Qué es una "pantalla": texto visible (con saltos de línea) + opciones + variables de Harlowe.
Se lee el estado con el modo debug de Harlowe (se activa en una copia temporal; el HTML original no se toca).
Comprueba también, en cada pantalla: sin errores de Harlowe, sin "undefined"/"NaN" ni macros sin interpretar.
Código de salida: 0 todo bien · 1 diferencias o errores.
"""
import argparse, hashlib, json, multiprocessing as mp, os, re, sys, tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Renombres de variables ya aprobados (nombre antiguo -> nuevo): el dorado se normaliza con ellos.
ALIAS_VARIABLES = {"rutas_diponiles_": "rutas_disponibles_"}
MAX_PANTALLAS = 20000

JS_SNAP = """() => {
  const ps = document.querySelectorAll('tw-passage'); const p = ps[ps.length - 1];
  const copia = p.cloneNode(true); copia.querySelectorAll('tw-sidebar').forEach(e => e.remove());
  const vars = {};
  document.querySelectorAll('tw-debugger div.variable-row[data-name]').forEach(r => {
    if (r.dataset.path || r.dataset.scope) return;
    const v = r.querySelector('.variable-value'); vars[r.dataset.name] = v ? v.innerText : '';
  });
  return { texto: copia.innerText.trim(), enlaces: [...p.querySelectorAll('tw-link')].map(x => x.innerText),
           vars: vars, errores: [...document.querySelectorAll('tw-error')].map(e => e.innerText) };
}"""
JS_CAMINO = """async (camino) => {
  const dormir = ms => new Promise(r => setTimeout(r, ms));
  const firma = () => { const ps = document.querySelectorAll('tw-passage'); const p = ps[ps.length - 1];
    const d = document.querySelector('tw-debugger');
    return ps.length + '|' + p.innerText + '|' + [...p.querySelectorAll('tw-link')].map(x => x.innerText).join('¦') + '|' + (d ? d.innerText : ''); };
  // Harlowe pinta algunas cosas con retraso: se espera a que la pantalla lleve 200 ms sin cambiar
  const estable = async () => { let ult = firma(), n = 0, t = 0;
    while (n < 8 && t < 4000) { await dormir(25); t += 25; const f = firma(); if (f === ult) n++; else { n = 0; ult = f; } } };
  await estable();
  for (const i of camino) {
    let l = null;
    for (let intento = 0; intento < 40 && !l; intento++) {   // si el enlace aún no está pintado, se espera hasta 2 s
      const ps = document.querySelectorAll('tw-passage'); const p = ps[ps.length - 1];
      l = p.querySelectorAll('tw-link')[i] || null;
      if (!l) await dormir(50);
    }
    if (!l) return false;
    l.click();
    await estable();
  }
  return true;
}"""

_pw = _browser = _page = None


def _iniciar(ruta_html):
    global _pw, _browser, _page
    from playwright.sync_api import sync_playwright
    _pw = sync_playwright().start()
    _browser = _pw.chromium.launch()
    _page = _browser.new_page()
    _page.goto("file://" + ruta_html)
    _page.wait_for_selector("tw-passage")


def _jugar(camino):
    _page.reload()
    _page.wait_for_selector("tw-passage")
    _page.wait_for_selector("tw-debugger", state="attached")
    if not _page.evaluate(JS_CAMINO, camino):
        return None
    return _page.evaluate(JS_SNAP)


def normalizar(snap):
    vars_ = {}
    for k, v in snap["vars"].items():
        for a, b in ALIAS_VARIABLES.items():
            k = k.replace(a, b)
        vars_[k] = v
    snap = dict(snap)
    snap["vars"] = dict(sorted(vars_.items()))
    return snap


def clave(snap):
    return hashlib.sha1(json.dumps([snap["texto"], snap["enlaces"], snap["vars"]], ensure_ascii=False).encode()).hexdigest()[:12]


def preparar_html(ruta):
    """Copia temporal con el modo debug de Harlowe activado (para leer variables)."""
    s = open(ruta, encoding="utf8").read()
    s2 = re.sub(r'(<tw-storydata\b[^>]*?) options="[^"]*"', r'\1 options="debug"', s, count=1)
    if s2 == s and 'options="debug"' not in s:
        raise SystemExit("No se pudo activar el modo debug en " + ruta)
    f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf8")
    f.write(s2); f.close()
    return f.name


def explorar(ruta_html, procesos):
    tmp = preparar_html(os.path.abspath(ruta_html))
    pantallas, aristas = {}, {}      # id -> snap ; id -> [id hijo por enlace]
    try:
        with mp.get_context("spawn").Pool(procesos, initializer=_iniciar, initargs=(tmp,)) as pool:
            inicio = normalizar(pool.apply(_jugar, ([],)))
            ini_id = clave(inicio)
            pantallas[ini_id] = inicio
            frontera = [(ini_id, [])]       # (id, camino)
            while frontera:
                tareas = [(pid, camino + [i]) for pid, camino in frontera for i in range(len(pantallas[pid]["enlaces"]))]
                resultados = pool.map(_jugar, [c for _, c in tareas], chunksize=4)
                nueva = []
                for (pid, camino), snap in zip(tareas, resultados):
                    if snap is None:
                        raise RuntimeError(f"Camino no reproducible: {camino}")
                    snap = normalizar(snap)
                    cid = clave(snap)
                    aristas.setdefault(pid, []).append(cid)
                    if cid not in pantallas:
                        snap["camino"] = camino
                        pantallas[cid] = snap
                        nueva.append((cid, camino))
                        if len(pantallas) > MAX_PANTALLAS:
                            raise RuntimeError("Demasiadas pantallas: ¿estado sin acotar?")
                frontera = nueva
                print(f"  pantallas: {len(pantallas)}", file=sys.stderr)
    finally:
        os.unlink(tmp)
    inicio["camino"] = []
    return {"inicio": ini_id, "pantallas": pantallas, "aristas": aristas}


def comprobar_pantallas(grafo):
    problemas = []
    for pid, s in grafo["pantallas"].items():
        c = s.get("camino", [])
        if s["errores"]:
            problemas.append((c, "error de Harlowe: " + s["errores"][0][:120]))
        t = s["texto"]
        for patron in ("undefined", "NaN", "[object", "(set:", "(if:", "(else:", "(print:", "(display:", "(goto:"):
            if patron in t:
                problemas.append((c, f"texto con «{patron}» visible"))
        if not s["enlaces"] and not re.search(r"(?i)fin|cap[ií]tulo|c[oó]digo", t):
            problemas.append((c, "pantalla sin salida ni aspecto de final"))
    return problemas


def diff_texto(a, b, n=3):
    import difflib
    sal = []
    for l in difflib.unified_diff(a.splitlines(), b.splitlines(), "dorado", "nuevo", lineterm="", n=0):
        if l.startswith(("+++", "---", "@@")):
            continue
        sal.append("    " + l[:160].replace("\n", "⏎"))
        if len(sal) >= n * 2:
            break
    return "\n".join(sal) if sal else "    (solo cambian espacios o saltos de línea: " + repr(a[-30:]) + " vs " + repr(b[-30:]) + ")"


def comparar(dor, nuevo):
    """Recorre ambos grafos a la vez, enlace a enlace, y lista las diferencias."""
    difs, visto, cola = [], set(), [(dor["inicio"], nuevo["inicio"], [])]
    while cola:
        g, n, camino = cola.pop(0)
        if (g, n) in visto:
            continue
        visto.add((g, n))
        sg, sn = dor["pantallas"][g], nuevo["pantallas"][n]
        d = []
        if sg["texto"] != sn["texto"]:
            d.append("texto distinto:\n" + diff_texto(sg["texto"], sn["texto"]))
        if sg["enlaces"] != sn["enlaces"]:
            d.append(f"opciones distintas: {sg['enlaces']} vs {sn['enlaces']}")
        if sg["vars"] != sn["vars"]:
            ks = sorted(k for k in set(sg["vars"]) | set(sn["vars"]) if sg["vars"].get(k) != sn["vars"].get(k))
            d.append("variables distintas: " + ", ".join(f"{k}: {sg['vars'].get(k)!r}→{sn['vars'].get(k)!r}" for k in ks[:6]))
        if d:
            difs.append((camino, d))
        hg, hn = dor["aristas"].get(g, []), nuevo["aristas"].get(n, [])
        for i in range(min(len(hg), len(hn))):
            cola.append((hg[i], hn[i], camino + [i]))
    return difs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("capitulo", type=int)
    ap.add_argument("--html")
    ap.add_argument("--dorado")
    ap.add_argument("--actualizar", action="store_true", help="grabar el dorado con este HTML")
    ap.add_argument("--procesos", type=int, default=2)
    a = ap.parse_args()
    html = a.html or os.path.join(RAIZ, f"Capitulo {a.capitulo}", "build", "index.html")
    dorado = a.dorado or os.path.join(RAIZ, "tests", "dorado", f"capitulo-{a.capitulo}.json")
    print(f"Explorando {os.path.relpath(html, RAIZ) if html.startswith(RAIZ) else html} ...", file=sys.stderr)
    grafo = explorar(html, a.procesos)
    print(f"Pantallas distintas: {len(grafo['pantallas'])} · enlaces recorridos: {sum(len(v) for v in grafo['aristas'].values())}")
    codigos = sorted({s['vars'].get('codigo_final', '') for s in grafo['pantallas'].values() if s['vars'].get('codigo_final', '') not in ('', 'an empty string')})
    if codigos:
        print(f"Códigos finales distintos: {len(codigos)}")
    problemas = comprobar_pantallas(grafo)
    for c, p in problemas[:15]:
        print(f"  ✗ camino {c}: {p}")
    if a.actualizar:
        os.makedirs(os.path.dirname(dorado), exist_ok=True)
        json.dump(grafo, open(dorado, "w", encoding="utf8"), ensure_ascii=False, indent=0, sort_keys=True)
        print("Dorado grabado:", os.path.relpath(dorado, RAIZ))
        return 1 if problemas else 0
    if not os.path.exists(dorado):
        print("No hay dorado. Grábalo con --actualizar tras revisar el juego.")
        return 1
    dor = json.load(open(dorado, encoding="utf8"))
    difs = comparar(dor, grafo)
    if len(dor["pantallas"]) != len(grafo["pantallas"]):
        print(f"  ✗ número de pantallas distinto: dorado {len(dor['pantallas'])} · nuevo {len(grafo['pantallas'])}")
    for camino, d in difs[:25]:
        print(f"  ✗ pantalla en camino {camino}:")
        for x in d:
            print("    · " + x)
    if len(difs) > 25:
        print(f"  ... y {len(difs) - 25} diferencias más")
    ok = not difs and not problemas and len(dor["pantallas"]) == len(grafo["pantallas"])
    print("RESULTADO:", "OK ✔ idéntico al dorado" if ok else "FALLA ✘")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
