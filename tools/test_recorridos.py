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
import argparse, hashlib, json, multiprocessing as mp, os, random, re, sys, tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Renombres de variables ya aprobados (nombre antiguo -> nuevo): el dorado se normaliza con ellos.
ALIAS_VARIABLES = {"rutas_diponiles_": "rutas_disponibles_"}
# Datamaps de estado agrupado: en vez de su resumen ("a datamap with N names") se leen sus claves
# (filas anidadas del panel de depuración) como variables "estado.cuchillo".
DATAMAPS_ESTADO = ["estado"]
_B = lambda v: "the boolean value '%s'" % ("true" if v else "false")
_S = lambda v: 'the string "%s"' % v
# Refactors de estado ya aprobados: variables antiguas -> forma nueva, como función de las antiguas.
# Se aplican al dorado (y a cualquier pantalla) al normalizar; una combinación que no está en la
# tabla se marca como NO MIGRABLE y hace fallar el test. Se quitan al regrabar el dorado.
MIGRACIONES_VARIABLES = [
    # T-004: cuchillo como enum en $estado's cuchillo (cuchillo, utilizado, aceptar, rechazar)
    (("cuchillo", "cuchillo_utilizado", "aceptar_cuchillo", "rechazar_cuchillo"), "estado.cuchillo", {
        (_B(0), _B(0), _B(0), _B(0)): _S("sin_ofrecer"),
        (_B(0), _B(0), _B(0), _B(1)): _S("rechazado"),
        (_B(1), _B(0), _B(1), _B(0)): _S("aceptado"),
        (_B(1), _B(1), _B(1), _B(0)): _S("utilizado"),
        (_B(0), _B(1), _B(1), _B(0)): _S("entregado"),
    }),
]
MAX_PANTALLAS = 5000
PASEOS = 40          # paseos aleatorios con semilla (cubren combinaciones de estado)
MAX_PASOS = 300

JS_SNAP = """() => {
  const ps = document.querySelectorAll('tw-passage'); const p = ps[ps.length - 1];
  // innerText solo respeta los saltos de línea (<br>) en elementos visibles: se oculta el icono de deshacer, no se clona
  const sb = p.querySelector('tw-sidebar'); const sbAntes = sb ? sb.style.display : '';
  if (sb) sb.style.display = 'none';
  const texto = p.innerText.trim();
  if (sb) sb.style.display = sbAntes;
  const vars = {};
  const datamaps = DATAMAPS_ESTADO;
  document.querySelectorAll('tw-debugger div.variable-row[data-name]').forEach(r => {
    if (r.dataset.scope) return;
    const ruta = r.dataset.path ? r.dataset.path.split(',') : [];
    if (ruta.length ? !datamaps.includes(ruta[0]) : datamaps.includes(r.dataset.name)) return;
    const v = r.querySelector('.variable-value'); vars[[...ruta, r.dataset.name].join('.')] = v ? v.innerText : '';
  });
  return { texto: texto, enlaces: [...p.querySelectorAll('tw-link')].map(x => x.innerText),
           vars: vars, errores: [...document.querySelectorAll('tw-error')].map(e => e.innerText) };
}"""
JS_SNAP = JS_SNAP.replace("DATAMAPS_ESTADO", json.dumps(DATAMAPS_ESTADO))
JS_CAMINO = """async ({camino, final}) => {
  const dormir = ms => new Promise(r => setTimeout(r, ms));
  const firmaDom = () => { const ps = document.querySelectorAll('tw-passage'); const p = ps[ps.length - 1];
    return ps.length + '|' + p.innerText + '|' + [...p.querySelectorAll('tw-link')].map(x => x.innerText).join('¦'); };
  const firmaPanel = () => { const d = document.querySelector('tw-debugger'); return d ? d.innerText : ''; };
  // Harlowe pinta algunas cosas con retraso, y su panel de variables va ~0,4 s por detrás de la pantalla.
  // Entre clics basta esperar a que la pantalla deje de cambiar; al terminar se espera también al panel.
  const estable = async (conPanel) => {
    let d = firmaDom(), p = firmaPanel(), td = performance.now(), tp = td;
    while (true) {
      await dormir(25);
      const ahora = performance.now(), d2 = firmaDom(), p2 = firmaPanel();
      if (d2 !== d) { d = d2; td = ahora; }
      if (p2 !== p) { p = p2; tp = ahora; }
      if (!conPanel && ahora - td >= 200) return;
      if (conPanel && ahora - td >= 600 && ahora - tp >= 250) return;
      if (ahora - td > 6000) return;
    }
  };
  await estable(false);
  for (const i of camino) {
    let l = null;
    for (let intento = 0; intento < 40 && !l; intento++) {   // si el enlace aún no está pintado, se espera hasta 2 s
      const ps = document.querySelectorAll('tw-passage'); const p = ps[ps.length - 1];
      l = p.querySelectorAll('tw-link')[i] || null;
      if (!l) await dormir(50);
    }
    if (!l) return false;
    l.click();
    await estable(false);
  }
  if (final) await estable(true);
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
    if not _page.evaluate(JS_CAMINO, {'camino': camino, 'final': True}):
        return None
    return _page.evaluate(JS_SNAP)


def _pasear(args):
    semilla, max_pasos = args
    rng = random.Random(semilla)
    _page.reload()
    _page.wait_for_selector("tw-debugger", state="attached")
    pasos = []
    for _ in range(max_pasos):
        _page.evaluate(JS_CAMINO, {'camino': [], 'final': True})
        snap = normalizar(_page.evaluate(JS_SNAP))
        pasos.append(snap)
        if not snap["enlaces"]:
            break
        _page.evaluate(JS_CAMINO, {'camino': [rng.randrange(len(snap["enlaces"]))], 'final': False})
    return pasos


def normalizar(snap):
    vars_ = {}
    for k, v in snap["vars"].items():
        for a, b in ALIAS_VARIABLES.items():
            k = k.replace(a, b)
        vars_[k] = v
    for antiguas, nueva, tabla in MIGRACIONES_VARIABLES:
        if any(a in vars_ for a in antiguas):
            combinacion = tuple(vars_.pop(a, None) for a in antiguas)
            vars_[nueva] = tabla.get(combinacion, "NO MIGRABLE: " + repr(combinacion))
    snap = dict(snap)
    snap["vars"] = dict(sorted(vars_.items()))
    return snap


def clave_pantalla(snap):
    return hashlib.sha1(json.dumps([snap["texto"], snap["enlaces"]], ensure_ascii=False).encode()).hexdigest()[:12]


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


def explorar(ruta_html, procesos, semillas=None, solo_paseos=False):
    tmp = preparar_html(os.path.abspath(ruta_html))
    pantallas, aristas = {}, {}      # id -> snap ; id -> [id hijo por enlace]
    try:
        with mp.get_context("spawn").Pool(procesos, initializer=_iniciar, initargs=(tmp,)) as pool:
            if solo_paseos:
                return pool.map(_pasear, [(sem, MAX_PASOS) for sem in semillas], chunksize=1)
            inicio = normalizar(pool.apply(_jugar, ([],)))
            ini_id = clave_pantalla(inicio)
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
                    cid = clave_pantalla(snap)
                    aristas.setdefault(pid, []).append(cid)
                    if cid not in pantallas:
                        snap["camino"] = camino
                        pantallas[cid] = snap
                        nueva.append((cid, camino))
                        if len(pantallas) > MAX_PANTALLAS:
                            raise RuntimeError("Demasiadas pantallas: ¿estado sin acotar?")
                frontera = nueva
                print(f"  pantallas: {len(pantallas)}", file=sys.stderr)
            paseos, pasos_snap = [], {}
            for pas in pool.map(_pasear, [(sem, MAX_PASOS) for sem in semillas], chunksize=1):
                ids = []
                for sn in pas:
                    k = clave(sn)
                    pasos_snap[k] = sn
                    ids.append(k)
                paseos.append(ids)
            print(f"  paseos: {len(paseos)}", file=sys.stderr)
    finally:
        os.unlink(tmp)
    inicio["camino"] = []
    return {"inicio": ini_id, "pantallas": pantallas, "aristas": aristas, "paseos": paseos, "pasos": pasos_snap}


def cobertura_paseo(pasos):
    c = {clave_pantalla(x) for x in pasos}
    c |= {"codigo:" + x["vars"].get("codigo_final", "") for x in pasos if x["vars"].get("codigo_final", "") not in ("", "an empty string")}
    return c


def seleccionar_semillas(html, procesos, n, salida):
    """Prueba las semillas 1..n y se queda con las que aportan cobertura nueva (voraz)."""
    paseos = explorar(html, procesos, semillas=list(range(1, n + 1)), solo_paseos=True)
    cubiertas, elegidas = set(), []
    for sem, pas in zip(range(1, n + 1), paseos):
        nuevo = cobertura_paseo([normalizar(x) for x in pas]) - cubiertas
        if nuevo:
            elegidas.append(sem)
            cubiertas |= nuevo
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    json.dump({"semillas": elegidas, "cubierto": len(cubiertas), "probadas": n}, open(salida, "w"), indent=1)
    print(f"Semillas elegidas: {elegidas} · pantallas y códigos cubiertos: {len(cubiertas)} (de {n} probadas)")


def comprobar_pantallas(grafo):
    problemas = []
    todas = list(grafo["pantallas"].values()) + list(grafo["pasos"].values())
    for s in todas:
        c = s.get("camino", "paseo")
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


def comparar_paseos(dor, nuevo):
    difs = []
    if len(dor["paseos"]) != len(nuevo["paseos"]):
        difs.append(([], [f"número de paseos distinto: {len(dor['paseos'])} vs {len(nuevo['paseos'])}"]))
    for n, (pg, pn) in enumerate(zip(dor["paseos"], nuevo["paseos"]), 1):
        for j in range(max(len(pg), len(pn))):
            kg = pg[j] if j < len(pg) else None
            kn = pn[j] if j < len(pn) else None
            if kg == kn:
                continue
            if kg is None or kn is None:
                difs.append((f"paseo {n}, paso {j}", ["el paseo " + ("termina antes" if kn is None else "sigue") + " que el dorado"]))
                break
            sg, sn = dor["pasos"][kg], nuevo["pasos"][kn]
            d = []
            if sg["texto"] != sn["texto"]:
                d.append("texto distinto:\n" + diff_texto(sg["texto"], sn["texto"]))
            if sg["enlaces"] != sn["enlaces"]:
                d.append(f"opciones distintas: {sg['enlaces']} vs {sn['enlaces']}")
            if sg["vars"] != sn["vars"]:
                ks = sorted(k for k in set(sg["vars"]) | set(sn["vars"]) if sg["vars"].get(k) != sn["vars"].get(k))
                d.append("variables distintas: " + ", ".join(f"{k}: {sg['vars'].get(k)!r}→{sn['vars'].get(k)!r}" for k in ks[:6]))
            if not d:
                continue   # misma pantalla; la clave cambia solo por variables migradas
            difs.append((f"paseo {n}, paso {j}", d))
            break          # tras la primera divergencia el paseo ya no es comparable
    return difs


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
    ap.add_argument("--seleccionar", type=int, metavar="N", help="probar N semillas y guardar las que aportan cobertura (tests/semillas/capitulo-N.json)")
    a = ap.parse_args()
    html = a.html or os.path.join(RAIZ, f"Capitulo {a.capitulo}", "build", "index.html")
    dorado = a.dorado or os.path.join(RAIZ, "tests", "dorado", f"capitulo-{a.capitulo}.json")
    fsem = os.path.join(RAIZ, "tests", "semillas", f"capitulo-{a.capitulo}.json")
    if a.seleccionar:
        seleccionar_semillas(html, a.procesos, a.seleccionar, fsem)
        return 0
    semillas = json.load(open(fsem))["semillas"] if os.path.exists(fsem) else list(range(1, PASEOS + 1))
    print(f"Explorando {os.path.relpath(html, RAIZ) if html.startswith(RAIZ) else html} ...", file=sys.stderr)
    grafo = explorar(html, a.procesos, semillas)
    print(f"Pantallas distintas: {len(grafo['pantallas'])} · enlaces recorridos: {sum(len(v) for v in grafo['aristas'].values())}")
    print(f"Paseos aleatorios: {len(grafo['paseos'])} · pasos distintos: {len(grafo['pasos'])}")
    codigos = sorted({s['vars'].get('codigo_final', '') for s in list(grafo['pantallas'].values()) + list(grafo['pasos'].values()) if s['vars'].get('codigo_final', '') not in ('', 'an empty string')})
    if codigos:
        print(f"Códigos finales vistos: {len(codigos)}")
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
    for parte in ("pantallas", "pasos"):     # el dorado también pasa por alias y migraciones
        dor[parte] = {k: normalizar(v) for k, v in dor[parte].items()}
    difs = comparar(dor, grafo) + comparar_paseos(dor, grafo)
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
