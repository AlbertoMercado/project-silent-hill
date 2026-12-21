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
Campos de texto (T-126): en una pantalla con un campo, cada enlace que lo envía («Entregar la clave», «Probar la
combinación») es una opción por cada valor de ENTRADAS (el campo se rellena y luego se pulsa el enlace); los demás
enlaces son una opción cada uno. Un capítulo sin campos (caps. 1 y 2) tiene las mismas opciones que antes.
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
    # vacía: la de T-004 (cuchillo del cap. 2 como enum) se quitó al regrabar el dorado en T-013
]
# Campos de texto (T-126): por capítulo, enlace que envía el campo -> valores que se prueban, en orden.
def _palabras(tabla):
    """Palabras de una tabla del código encadenado en shared/logic/codigo_datos.twee (p. ej. «cap2»)."""
    s = open(os.path.join(RAIZ, "shared", "logic", "codigo_datos.twee"), encoding="utf8").read()
    bloque = s.split(f"$codigo_tablas's {tabla} to (dm:", 1)[1].split("}", 1)[0]
    return re.findall(r'^"([A-Z][A-Z-]*)", \(dm:', bloque, re.M)


# Claves del cap. 3 con las que se juega el cap. 4 (T-187): una por rama de entrada del diseño (diseno/cap4/diseno.md,
# D4-04 a D4-06). Cada una: (registro de entrada: solo lo que cambia respecto a la base, cordura, palabra de afinidad,
# posiciones del registro: None = las del cap. 3 de hoy, 14 = versión antigua sin la escalera, regla del registro 5).
_BASE_CAP3 = dict(verdad=0, cuchillo="nunca", dibujo="no", encuentro_cap2="no", herida_cap2="no", cuchillo_cap2="sin_ofrecer",
                  cheshire_cap2="sin_encuentro", salida_cap3="puerta", acertijo_cap3="sin_encontrar",
                  deportista_cap3="sin_ayudar", justin_cap3="sin_visitar", expedientes_cap3="sin_leer",
                  cheshire_hall_cap3="no", habitacion_207_cap3="sin_explorar", escalera_cap3="sin_visitar")
_CLAVES_CAP4 = [
    (dict(), "3", "FOG", None),                                                     # por la puerta, sin nada
    (dict(salida_cap3="patio", dibujo="si"), "2", "WIND", None),                    # por el patio con el dibujo (+5)
    (dict(escalera_cap3="visitada", encuentro_cap2="si", cuchillo="guardado"), "1", "RAIN", None),  # Cheshire en la valla
    (dict(dibujo="si", justin_cap3="visitada"), "4", "SNOW", None),                 # dibujo desde el cap. 3, vio al chico
    (dict(verdad=1, cuchillo="usado", dibujo="si", salida_cap3="patio", expedientes_cap3="leidos",
          cuchillo_cap2="utilizado"), "3", "FOG", None),                            # Verdad 1: la grabadora; brazos marcados
    (dict(cuchillo="guardado", escalera_cap3="visitada"), "4", "RAIN", 14),         # versión de 14 posiciones: escalera desconocida
]


def _claves_cap3():
    """Claves válidas del cap. 3 (PALABRA_REGISTRO_C_A, P-003) para entrar en el cap. 4, con el registro y el carácter de
    control de tools/test_codigo.py (codificar), más una con la PALABRA mala (Cheshire dice qué pieza falla,
    _frag/cap4/codigo/erroneo). La PALABRA sale de la tabla cap3 de shared/logic/codigo_datos.twee."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import test_codigo as tc
    posiciones, alfabeto, _ = tc.registro()
    palabras = {}
    for palabra, texto in tc.tablas()["cap3"].items():
        d = tc.decisiones(texto)
        palabras[(d["fragmentos"], d["cuchillo"], d["dibujo"])] = palabra
    claves = []
    for cambios, c, a, hasta in _CLAVES_CAP4:
        valores = dict(_BASE_CAP3, **cambios)
        registro = tc.codificar(valores, posiciones, c, a, alfabeto, hasta or tc.n_cap3(posiciones))
        palabra = palabras[(str(valores["verdad"]), valores["cuchillo"], valores["dibujo"])]
        claves.append(f"{palabra}_{registro}_{c}_{a}")
    mala = "NADA_" + claves[0].split("_", 1)[1]
    return claves + [mala, "KNIFE"]   # KNIFE: una palabra del cap. 2 sola, incompleta (reacción común «incompleto», T-194)


def entradas(capitulo):
    if capitulo == 3:
        # La clave: un vacío y una errónea (Cheshire reacciona y se reintenta) y todas las palabras del cap. 2,
        # UNKNOWN incluida (D-02). La combinación del candado: la buena (M-13) y una mala (Candado Fallido).
        return {"Entregar la clave": ["", "NADA"] + _palabras("cap2"), "Probar la combinación": ["0812", "1234"]}
    if capitulo == 4:
        # La clave: un vacío, las válidas de _CLAVES_CAP4, una con la PALABRA mala (T-187) y una incompleta (T-194).
        return {"Entregar la clave": [""] + _claves_cap3()}
    return {}


ENTRADAS = {}


def grafo_completo(capitulo):
    """Si se recorre el grafo entero de pantallas. Desde el cap. 3 no (T-126; el 4, T-187): cada una de las 22 claves multiplica todo
    el capítulo y cada pantalla se vuelve a jugar desde el principio, así que el dorado son la pantalla inicial y los
    paseos con semilla (tests/semillas/), que se eligen con --seleccionar por cobertura de pantallas y de códigos."""
    return capitulo < 3


def opciones(snap, entradas_=None):
    """Lo que se puede hacer en una pantalla: el índice de un enlace o [valor del campo, índice del enlace]."""
    tabla = ENTRADAS if entradas_ is None else entradas_
    ops = []
    for i, t in enumerate(snap["enlaces"]):
        if snap.get("entrada") and t in tabla:
            ops += [[v, i] for v in tabla[t]]
        else:
            ops.append(i)
    return ops


# Único enlace del Game Over (_frag/juego/reiniciar, shared/juego/juego.twee): (restart:) recarga la página y el paseo
# perdería su contexto. Un paseo termina ahí, como en un final (T-187: en el cap. 4 la persecución lleva a menudo al Game Over).
ENLACE_REINICIO = "Volver a empezar el capítulo"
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
           entrada: !!p.querySelector('input, textarea'),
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
  for (const paso of camino) {
    const i = Array.isArray(paso) ? paso[1] : paso;
    if (Array.isArray(paso)) {   // [valor, índice]: se rellena el campo de texto y luego se pulsa el enlace (T-126)
      const ps = document.querySelectorAll('tw-passage');
      const campo = ps[ps.length - 1].querySelector('input, textarea');
      if (!campo) return false;
      campo.value = paso[0];
      campo.dispatchEvent(new Event('input', { bubbles: true }));
      await dormir(50);
    }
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


def _iniciar(ruta_html, entradas_=None):
    global _pw, _browser, _page, ENTRADAS
    ENTRADAS = entradas_ or {}
    from playwright.sync_api import sync_playwright
    _pw = sync_playwright().start()
    _browser = _pw.chromium.launch()
    _page = _browser.new_page()
    _page.goto("file://" + ruta_html)
    _page.wait_for_selector("tw-passage")


def _recargar():
    """Recarga desde cero. Borra antes localStorage: el aviso de contenido guarda ahí «no volver a mostrar» (T-074,
    shared/logic/aviso.twee), y sin borrarlo un camino que lo pulse cambiaría el arranque de los siguientes (T-119)."""
    _page.evaluate("() => { try { localStorage.clear(); } catch (e) {} }")
    _page.reload()


def _jugar(camino):
    _recargar()
    _page.wait_for_selector("tw-passage")
    _page.wait_for_selector("tw-debugger", state="attached")
    if not _page.evaluate(JS_CAMINO, {'camino': camino, 'final': True}):
        return None
    return _page.evaluate(JS_SNAP)


def _pasear(args):
    semilla, max_pasos = args
    rng = random.Random(semilla)
    _recargar()
    _page.wait_for_selector("tw-debugger", state="attached")
    pasos = []
    for _ in range(max_pasos):
        _page.evaluate(JS_CAMINO, {'camino': [], 'final': True})
        snap = normalizar(_page.evaluate(JS_SNAP))
        pasos.append(snap)
        if not snap["enlaces"] or snap["enlaces"] == [ENLACE_REINICIO]:
            break
        ops = opciones(snap)
        _page.evaluate(JS_CAMINO, {'camino': [ops[rng.randrange(len(ops))]], 'final': False})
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
    # El panel de variables de Harlowe 3.3.9 deja de añadir filas pasadas 500 (contando las anidadas, hasta 4
    # niveles): con tablas grandes (el registro del código, T-180) las últimas variables creadas no salían y el
    # test las daba por ausentes. Solo en esta copia se sube el tope; el juego publicado no cambia.
    tope = "500<o.length||(o.push(e)"
    if s2.count(tope) != 1:
        raise SystemExit("No se encontró el tope de filas del panel de Harlowe en " + ruta)
    s2 = s2.replace(tope, "100000<o.length||(o.push(e)")
    f = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf8")
    f.write(s2); f.close()
    return f.name


def explorar(ruta_html, procesos, semillas=None, solo_paseos=False, entradas_=None, grafo=True):
    tmp = preparar_html(os.path.abspath(ruta_html))
    entradas_ = ENTRADAS if entradas_ is None else entradas_
    pantallas, aristas = {}, {}      # id -> snap ; id -> [id hijo por enlace]
    try:
        with mp.get_context("spawn").Pool(procesos, initializer=_iniciar, initargs=(tmp, entradas_)) as pool:
            if solo_paseos:
                return pool.map(_pasear, [(sem, MAX_PASOS) for sem in semillas], chunksize=1)
            inicio = normalizar(pool.apply(_jugar, ([],)))
            ini_id = clave_pantalla(inicio)
            pantallas[ini_id] = inicio
            frontera = [(ini_id, [])] if grafo else []      # (id, camino)
            while frontera:
                tareas = [(pid, camino + [o]) for pid, camino in frontera for o in opciones(pantallas[pid], entradas_)]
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


def seleccionar_semillas(html, procesos, n, salida, maximo=None):
    """Prueba las semillas 1..n y se queda con las que aportan cobertura nueva (voraz). Con `maximo` (T-126), como
    mucho esas: en cada vuelta, la que más cobertura nueva aporta (en el cap. 3 casi todos los paseos aportan algo,
    porque el HUD cambia el texto, y sin tope serían más de 150 paseos en cada CI)."""
    paseos = explorar(html, procesos, semillas=list(range(1, n + 1)), solo_paseos=True)
    cobertura = {sem: cobertura_paseo([normalizar(x) for x in pas]) for sem, pas in zip(range(1, n + 1), paseos)}
    cubiertas, elegidas = set(), []
    if maximo is None:
        for sem in range(1, n + 1):
            nuevo = cobertura[sem] - cubiertas
            if nuevo:
                elegidas.append(sem)
                cubiertas |= nuevo
    else:
        while len(elegidas) < maximo:
            sem = max((s for s in cobertura if s not in elegidas), key=lambda s: (len(cobertura[s] - cubiertas), -s), default=None)
            if sem is None or not cobertura[sem] - cubiertas:
                break
            elegidas.append(sem)
            cubiertas |= cobertura[sem]
        elegidas.sort()
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    datos = {"semillas": elegidas, "cubierto": len(cubiertas), "probadas": n}
    if maximo is not None:
        datos["maximo"] = maximo
    json.dump(datos, open(salida, "w"), indent=1)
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
    ap.add_argument("--maximo", type=int, metavar="K", help="con --seleccionar: como mucho K semillas, las que más cubren")
    a = ap.parse_args()
    global ENTRADAS
    ENTRADAS = entradas(a.capitulo)
    html = a.html or os.path.join(RAIZ, f"Capitulo {a.capitulo}", "build", "index.html")
    dorado = a.dorado or os.path.join(RAIZ, "tests", "dorado", f"capitulo-{a.capitulo}.json")
    fsem = os.path.join(RAIZ, "tests", "semillas", f"capitulo-{a.capitulo}.json")
    if a.seleccionar:
        seleccionar_semillas(html, a.procesos, a.seleccionar, fsem, a.maximo)
        return 0
    semillas = json.load(open(fsem))["semillas"] if os.path.exists(fsem) else list(range(1, PASEOS + 1))
    print(f"Explorando {os.path.relpath(html, RAIZ) if html.startswith(RAIZ) else html} ...", file=sys.stderr)
    grafo = explorar(html, a.procesos, semillas, grafo=grafo_completo(a.capitulo))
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
