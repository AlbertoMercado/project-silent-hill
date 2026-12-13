#!/usr/bin/env python3
"""Pruebas del código encadenado entre capítulos (T-026, docs/CODIGO-ENCADENADO.md).

Compila con Tweego shared/logic + tests/codigo/ + un pasaje de casos generado aquí, lo ejecuta en Chromium
(Playwright) y comprueba cada caso: códigos válidos, inválidos, antiguos del cap. 2, normalización,
cadenas incompletas o con eslabones de más, intentos, y la ida y vuelta (generar un código y volver a leerlo).
Además revisa las tablas de shared/logic/codigo_datos.twee sin navegador.

Uso: python3 tools/test_codigo.py          (código de salida 0 = todo bien)
     python3 tools/test_codigo.py --estatico   (solo las comprobaciones sin navegador ni Tweego)
"""
import json
import os
import re
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATOS = os.path.join(RAIZ, 'shared', 'logic', 'codigo_datos.twee')
LOGICA = os.path.join(RAIZ, 'shared', 'logic', 'codigo.twee')
COMBINACIONES_CAP2 = os.path.join(RAIZ, 'tests', 'combinaciones', 'capitulo-2.json')
fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    if not condicion:
        fallos += 1
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))


# ---------------------------------------------------------------- tablas (sin navegador)
FILA = re.compile(r'^"([^"]+)", \(dm:(.*?)\)\)*,?\)*$')


def tablas():
    """{nombre: {palabra: texto del datamap}} de las tablas de capítulo y de afinidad."""
    out, actual = {}, None
    for linea in open(DATOS, encoding='utf-8'):
        linea = linea.strip()
        m = re.match(r"\(set:\$codigo_tablas's (\w+) to \(dm:\s*$", linea)
        if m:
            actual = out.setdefault(m.group(1), {})
            continue
        m = FILA.match(linea) if actual is not None else None
        if m:
            actual[m.group(1)] = m.group(2)
        m2 = re.match(r'^"([^"]+)", "(\w+)"[,)]', linea) if actual is not None else None
        if m2:
            actual[m2.group(1)] = m2.group(2)
        if linea.endswith('))') and not linea.startswith('"'):
            actual = None
    return out


def palabras_final_cap2():
    """Palabras que escribe hoy el Final del cap. 2: las de tests/combinaciones/capitulo-2.json, que
    tools/contar_combinaciones.py saca jugando el Final (desde T-035 genera la palabra con _frag/codigo/generar)."""
    return set(json.load(open(COMBINACIONES_CAP2, encoding='utf-8'))['combinaciones'].values())


def decisiones(texto_dm):
    """'"a", "x", "b", 0' -> {'a': 'x', 'b': '0'}"""
    trozos = [x.strip().strip('"') for x in texto_dm.split(',')]
    return dict(zip(trozos[::2], trozos[1::2]))


def combinaciones_alcanzables(t):
    """Cada combinación que alcanza el capítulo (tests/combinaciones/, tools/contar_combinaciones.py) tiene en su
    tabla una palabra con exactamente esas decisiones, y la tabla no tiene palabras que no salgan de ninguna (T-023)."""
    carpeta = os.path.join(RAIZ, 'tests', 'combinaciones')
    ficheros = sorted(f for f in os.listdir(carpeta) if re.fullmatch(r'capitulo-\d+\.json', f))
    comprobar('hay combinaciones alcanzables de los caps. 2 y 3', {'capitulo-2.json', 'capitulo-3.json'} <= set(ficheros), ficheros)
    for f in ficheros:
        n = int(re.search(r'\d+', f).group())
        datos = json.load(open(os.path.join(carpeta, f), encoding='utf-8'))
        tabla = {p: decisiones(d) for p, d in t.get(f'cap{n}', {}).items()}
        for clave, palabra in datos['combinaciones'].items():
            esperado = dict(zip(datos['dimensiones'], clave.split('|')))
            real = {k: v for k, v in tabla.get(palabra, {}).items() if k in esperado}
            comprobar(f'cap{n}: {palabra} = {clave}', real == esperado, real)
        sobran = set(tabla) - set(datos['combinaciones'].values()) - {'UNKNOWN'}
        comprobar(f'cap{n}: toda palabra de la tabla (menos UNKNOWN) sale de una combinación alcanzable', not sobran, sobran)
        desconocidas = sorted(p for p, d in tabla.items() if p != 'UNKNOWN' and 'desconocido' in d.values())
        comprobar(f'cap{n}: solo UNKNOWN lleva «desconocido»', not desconocidas, desconocidas)


def estaticas():
    t = tablas()
    comprobar('hay tablas cap2, cap3 y afinidad', {'cap2', 'cap3', 'afinidad'} <= set(t), sorted(t))
    for nombre, filas in t.items():
        if not (nombre.startswith('cap') or nombre == 'afinidad'):
            continue
        for p in filas:
            comprobar(f'{nombre}: «{p}» es válida (mayúsculas, sin «_», sin espacios, no es un número)',
                      re.fullmatch(r'[A-Z0-9][A-Z0-9-]*', p) and not p.isdigit(), p)
        if nombre.startswith('cap'):
            decisiones = [d for p, d in filas.items() if p != 'UNKNOWN']
            dup = {d for d in decisiones if decisiones.count(d) > 1}
            comprobar(f'{nombre}: ninguna combinación de decisiones tiene dos palabras', not dup, dup)
    vistas = {}
    for nombre, filas in t.items():
        if nombre.startswith('cap') or nombre == 'afinidad':
            for p in filas:
                vistas.setdefault(p, []).append(nombre)
    repetidas = {p: n for p, n in vistas.items() if len(n) > 1}
    comprobar('ninguna palabra se repite entre tablas (cap2, cap3…, afinidad)', not repetidas, repetidas)
    comprobar('afinidad: una palabra por tramo', sorted(t.get('afinidad', {}).values()) ==
              ['aliada', 'complice', 'hostil', 'recelosa'], t.get('afinidad'))
    finales = palabras_final_cap2()
    comprobar('el Final del cap. 2 tiene palabras', len(finales) >= 19, finales)
    falta = finales - set(t.get('cap2', {}))
    comprobar('compatibilidad: toda palabra que hoy da el Final del cap. 2 está en la tabla', not falta, falta)
    combinaciones_alcanzables(t)
    for f in (DATOS, LOGICA):
        texto = open(f, encoding='utf-8').read()
        for nombre, cuerpo in re.findall(r'^:: (\S+) \[[^\]]*\]\n(.*?)(?=^:: |\Z)', texto, re.M | re.S):
            if nombre.startswith('_frag/'):
                comprobar(f'{nombre}: empieza con <!-- lee: ... | escribe: ... -->',
                          cuerpo.startswith('<!-- lee:') and '| escribe:' in cuerpo.split('-->')[0])
            for linea in cuerpo.splitlines():
                n = len(re.findall(r'\((?:set|if|else|unless):', linea))
                if n > 1:
                    comprobar(f'{nombre}: un (set:)/(if:)/(else:) por línea', False, linea)


# ---------------------------------------------------------------- casos (con navegador)
# Afinidad (M-08) y cordura (D-03) esperadas al empezar el cap. 3 con cada palabra del cap. 2: (afinidad, cordura)
ESPERADO_CAP3 = {
    'SPEED': (50, 4), 'IGNORE': (45, 4), 'ANGRY': (40, 4), 'HELP': (60, 4), 'SCARE': (50, 4),
    'BLOOD': (50, 3), 'REJECT': (45, 3), 'FEAR': (45, 4), 'MY-WAY': (40, 4), 'MAD': (35, 4),
    'OUR-WAY': (55, 4), 'NOTHING': (45, 4), 'HIDDEN': (55, 4), 'CHANGE': (50, 4), 'CRAZY': (45, 4),
    'NO-ESCAPE': (65, 4), 'GRATEFUL': (55, 4), 'KNIFE': (55, 4), 'HOPE': (45, 4), 'UNKNOWN': (50, 4),
}
OK4 = 'KNIFE_SOUVENIRS_2_SNOW'
# (id, capítulo, entrada, resultado, erróneos, afinidad, cordura, verdad)  None = no se comprueba
CASOS = [
    ('vacio', 3, '', 'vacio', '', None, None, None),
    ('blancos', 3, '   ', 'vacio', '', None, None, None),
    ('minusculas', 3, ' my-way ', 'valido', '', 40, 4, 0),
    ('espacios', 3, 'kn ife', 'valido', '', 55, 4, 0),
    ('palabra-mala', 3, 'FOO', 'erroneo', '1', None, None, None),
    ('my-way-separado', 3, 'MY_WAY', 'sobrante', '', None, None, None),
    ('guion-final', 3, 'KNIFE_', 'sobrante', '', None, None, None),
    ('guion-inicial', 3, '_KNIFE', 'sobrante', '', None, None, None),
    ('solo-guion', 3, '_', 'sobrante', '', None, None, None),
    ('cap4-en-cap3', 3, OK4, 'sobrante', '', None, None, None),
    ('cap4-valido', 4, OK4, 'valido', '', 75, 2, 1),
    ('cap4-minusculas', 4, ' knife_souvenirs_2_snow ', 'valido', '', 75, 2, 1),
    ('cap4-antiguo', 4, 'KNIFE', 'incompleto', '', None, None, None),
    ('cap4-sin-estado', 4, 'KNIFE_SOUVENIRS', 'incompleto', '', None, None, None),
    ('cap4-sin-afinidad', 4, 'KNIFE_SOUVENIRS_2', 'incompleto', '', None, None, None),
    ('cap4-cordura-5', 4, 'KNIFE_SOUVENIRS_5_SNOW', 'erroneo', '3', None, None, None),
    ('cap4-cordura-0', 4, 'KNIFE_SOUVENIRS_0_SNOW', 'erroneo', '3', None, None, None),
    ('cap4-afinidad-mala', 4, 'KNIFE_SOUVENIRS_2_ALIADA', 'erroneo', '4', None, None, None),
    ('cap4-cap2-malo', 4, 'FOO_SOUVENIRS_2_SNOW', 'erroneo', '1', None, None, None),
    ('cap4-orden-cambiado', 4, 'KNIFE_SOUVENIRS_SNOW_2', 'erroneo', '3,4', None, None, None),
    ('cap4-eslabon-vacio', 4, 'KNIFE__2_SNOW', 'erroneo', '2', None, None, None),
    ('cap4-sobra', 4, OK4 + '_X', 'sobrante', '', None, None, None),
    ('cap4-unknown', 4, 'UNKNOWN_UNARMED_4_FOG', 'valido', '', 40, 4, 0),
    ('cap4-hostil', 4, 'MAD_PAST_1_RAIN', 'valido', '', 25, 1, 1),
    ('cap4-complice', 4, 'HELP_SKETCH_3_WIND', 'valido', '', 60, 3, 0),
    ('cap5-valido', 5, 'HOPE_PAST_RELLENO-4-B_1_RAIN', 'valido', '', 25, 1, 2),
    ('cap5-falta-cap4', 5, 'HOPE_PAST_1_RAIN', 'incompleto', '', None, None, None),
    ('cap5-cap3-malo', 5, 'HOPE_RELLENO-4-B_RELLENO-4-B_1_RAIN', 'erroneo', '2', None, None, None),
]
for palabra, (afi, cor) in ESPERADO_CAP3.items():
    CASOS.append(('antiguo-' + palabra, 3, palabra, 'valido', '', afi, cor, 0))
# Intentos: se acumulan con cada código no válido y no se reinician con uno válido
# T-080: intentos se queda en 3 (las reacciones solo distinguen 1, 2 y 3 o más, D-32); el vacío también cuenta
SECUENCIA = [('int-1', 'FOO', 1), ('int-2', 'BAR', 2), ('int-3', 'BAZ', 3), ('int-4', 'QUX', 3), ('int-5', '', 3),
             ('int-6', 'KNIFE', 3)]

FILAS_CAP3 = {}
PALABRA_TRAMO = {}  # tramo -> palabra de afinidad (de _datos/codigo/comun)
AFINIDADES = [0, 24, 25, 26, 50, 51, 74, 75, 100]
LOTE = 8
TRAMO_INICIO = lambda a: 25 if a <= 25 else 40 if a <= 50 else 60 if a < 75 else 75  # noqa: E731


def dm_harlowe(texto_dm):
    return '(dm:' + texto_dm + ')'


def casos_twee():
    global FILAS_CAP3, PALABRA_TRAMO
    FILAS_CAP3 = tablas()['cap3']
    PALABRA_TRAMO = {tramo: p for p, tramo in tablas()['afinidad'].items()}
    filas = []
    # la secuencia de intentos va primero: tiene que caer entera en el mismo lote
    for (i, entrada, _n) in SECUENCIA:
        filas.append(f'(dm:"tipo","comprobar","id","{i}","capitulo",3,"entrada","{entrada}","reiniciar",{"true" if i == "int-1" else "false"})')
    for (i, cap, entrada, *_r) in CASOS:
        filas.append(f'(dm:"tipo","comprobar","id","{i}","capitulo",{cap},"entrada","{entrada}","reiniciar",true)')
    # Ida y vuelta: todas las palabras del cap. 3, los bordes de cada tramo de afinidad y las 4 corduras
    palabras = list(FILAS_CAP3)
    combinaciones = [(palabras[0], a, i % 4 + 1) for i, a in enumerate(AFINIDADES)]
    combinaciones += [(p, AFINIDADES[i % len(AFINIDADES)], i % 4 + 1) for i, p in enumerate(palabras[1:])]
    for palabra, afi, cor in combinaciones:
        filas.append(f'(dm:"tipo","generar","id","gen-{palabra}-{afi}-{cor}","previa","KNIFE",'
                     f'"afinidad",{afi},"cordura",{cor},"decisiones",{dm_harlowe(FILAS_CAP3[palabra])})')
    filas.append('(dm:"tipo","generar","id","gen-inexistente-50-4","previa","KNIFE","afinidad",50,"cordura",4,'
                 '"decisiones",(dm:"fragmentos",9))')
    cap2 = tablas()['cap2']
    filas.append(f'(dm:"tipo","generar2","id","cap2-HELP","decisiones",{dm_harlowe(cap2["HELP"])})')
    # Harlowe tarda de forma cuadrática con muchos casos en un mismo pasaje: se reparten en lotes (una página cada uno)
    return [':: Casos [startup]\n{\n(set:$casos to (a:\n' + ',\n'.join(filas[i:i + LOTE]) + '))\n}\n'
            for i in range(0, len(filas), LOTE)]


def ejecutar():
    from playwright.sync_api import sync_playwright
    texto, errores = '', []
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        nav = pw.chromium.launch()
        pag = nav.new_page()
        for n, lote in enumerate(casos_twee()):
            casos = os.path.join(tmp, 'casos.twee')
            open(casos, 'w', encoding='utf-8').write(lote)
            html = os.path.join(tmp, f'pruebas{n}.html')
            r = subprocess.run(['tweego', '-o', html, os.path.join(RAIZ, 'shared', 'logic'),
                                os.path.join(RAIZ, 'tests', 'codigo'), casos], env=env, capture_output=True, text=True)
            if r.returncode:
                comprobar('Tweego compila el arnés', False, r.stderr.strip())
                nav.close()
                return
            pag.goto('file://' + html)
            pag.wait_for_function("() => document.querySelector('tw-passage') && "
                                  "document.querySelector('tw-passage').innerText.includes('FIN-PRUEBAS')", timeout=60000)
            texto += pag.evaluate("() => document.querySelector('tw-passage').innerText") + '\n'
            errores += pag.evaluate("() => [...document.querySelectorAll('tw-error')].map(e => e.innerText)")
        nav.close()
    comprobar('Tweego compila el arnés y se ejecutan todos los lotes', True)
    comprobar('sin errores de Harlowe', not errores, errores[:3])
    lineas = {}
    for linea in texto.splitlines():
        if linea.startswith('#'):
            partes = linea[1:].split(';')
            lineas[partes[0]] = partes[1:]

    for (i, _cap, entrada, res, malos, afi, cor, ver) in CASOS:
        r = lineas.get(i)
        if r is None:
            comprobar(f'{i}: hay resultado', False, 'sin línea')
            continue
        obtenido = (r[0], r[1])
        comprobar(f'{i}: «{entrada}» -> {res} {malos}'.rstrip(), obtenido == (res, malos), obtenido)
        if afi is not None:
            comprobar(f'{i}: afinidad {afi}, cordura {cor}, verdad {ver}', r[4:7] == [str(afi), str(cor), str(ver)], r[4:7])
        else:
            comprobar(f'{i}: un código no válido no toca $estado', r[4] == '-', r[4:])
    comprobar('UNKNOWN es válido sin estado (D-02)', lineas.get('antiguo-UNKNOWN', [''] * 3)[2] == 'true')
    comprobar('KNIFE no es «sin estado»', lineas.get('antiguo-KNIFE', [''] * 3)[2] == 'false')
    for (i, _e, n) in SECUENCIA:
        comprobar(f'{i}: intentos = {n}', lineas.get(i, [''] * 4)[3] == str(n), lineas.get(i))

    generados = 0
    for clave, r in lineas.items():
        if not clave.startswith('gen-') or 'inexistente' in clave:
            continue
        generados += 1
        palabra, afi, cor = re.match(r'gen-(.+)-(\d+)-(\d+)$', clave).groups()
        tramo = TRAMO_INICIO(int(afi))
        nombre_tramo = {25: 'hostil', 40: 'recelosa', 60: 'complice', 75: 'aliada'}[tramo]
        esperado = f'KNIFE_{palabra}_{cor}_{PALABRA_TRAMO[nombre_tramo]}'
        verdad = re.search(r'"fragmentos", (\d)', FILAS_CAP3[palabra]).group(1)
        comprobar(f'{clave}: genera {esperado}', r[0] == esperado, r[0])
        comprobar(f'{clave}: se vuelve a leer en el cap. 4 con el mismo estado',
                  r[1:7] == ['valido', 'true', str(tramo), cor, verdad, 'cap2,cap3'], r[1:7])
    comprobar('se prueban todas las palabras del cap. 3', generados >= len(FILAS_CAP3), generados)
    comprobar('decisiones que no están en la tabla -> código vacío', lineas.get('gen-inexistente-50-4', ['x'])[0] == '',
              lineas.get('gen-inexistente-50-4'))
    comprobar('cap. 2: generar da solo la palabra (HELP)', lineas.get('cap2-HELP') == ['HELP'], lineas.get('cap2-HELP'))


if __name__ == '__main__':
    estaticas()
    if '--estatico' not in sys.argv:
        ejecutar()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
