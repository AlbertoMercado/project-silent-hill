#!/usr/bin/env python3
"""Pruebas del código entre capítulos (T-026; registro posicional, P-003 y T-158; docs/CODIGO-ENCADENADO.md).

Compila con Tweego shared/logic + tests/codigo/ + un pasaje de casos generado aquí, lo ejecuta en Chromium
(Playwright) y comprueba cada caso: la palabra del cap. 2 al empezar el cap. 3 (antiguas, normalización, intentos);
desde el cap. 4, PALABRA_REGISTRO_C_A (piezas de menos o de más, longitudes de versión, caracteres y control,
versiones antiguas con «desconocido»), y la ida y vuelta (generar un código con registro y volver a leerlo:
cada palabra del cap. 3, releída en el cap. 4, y cada palabra del cap. 4, releída en el cap. 5; T-180).
El carácter de control se replica aquí (control()), así que cada código generado se compara con el esperado.
Además revisa sin navegador las tablas de shared/logic/codigo_datos.twee: palabras, alfabeto y posiciones del registro.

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


REGISTRO = re.compile(r'^\(dm:"clave", "(\w+)", "clase", "(\w+)", "desde", (\d+), "valores", \(dm:(.*)\)\),?\)*$')
# Secuencias que el registro no puede formar nunca (P-003, regla del registro 9; ampliable)
PROHIBIDAS = ['KMS', 'KYS', 'FCK', 'FUCK', 'SEX', 'KILL', 'DIE', 'CUT', 'NAZI']


def registro():
    """Posiciones del registro en orden: [(clave, clase, desde, {valor: carácter})], alfabeto, longitudes {capN: [..]}."""
    texto = open(DATOS, encoding='utf-8').read()
    posiciones = []
    for linea in texto.splitlines():
        m = REGISTRO.match(linea.strip())
        if m:
            posiciones.append((m.group(1), m.group(2), int(m.group(3)), dict(re.findall(r'"([^"]+)", "([^"]+)"', m.group(4)))))
    alfabeto = re.search(r'alfabeto to "([A-Z]+)"', texto).group(1)
    longitudes = {}
    for cap, lista in re.findall(r"longitudes's (cap\d+) to \(a:([\d, ]+)\)", texto):
        longitudes[cap] = [int(x) for x in lista.split(',')]
    return posiciones, alfabeto, longitudes


CONTROL_AFINIDAD = {'RAIN': 1, 'FOG': 2, 'WIND': 3, 'SNOW': 4}


def control(cadena, c, a, alfabeto):
    """Réplica de _frag/codigo/control: suma(índice × (posición + 1)) + C × 31 + A × 37, módulo el alfabeto."""
    suma = int(c) * 31 + CONTROL_AFINIDAD[a] * 37 + sum(alfabeto.index(ch) * (i + 1) for i, ch in enumerate(cadena, 1))
    return alfabeto[suma % len(alfabeto)]


def codificar(valores, posiciones, c, a, alfabeto, hasta=None):
    """Registro (con control) de un datamap clave -> valor, con las posiciones 1..hasta."""
    cadena = ''.join(v[str(valores[k])] for k, _cl, _d, v in posiciones[:hasta])
    return cadena + control(cadena, c, a, alfabeto)


def estaticas_registro():
    posiciones, alfabeto, longitudes = registro()
    comprobar('registro: hay posiciones', len(posiciones) >= 14, len(posiciones))
    comprobar('alfabeto: sin vocales, sin Y, sin F y sin caracteres confundibles (P-003)',
              not set(alfabeto) & set('AEIOUYBFGLQSZ0123456789') and len(set(alfabeto)) == len(alfabeto), alfabeto)
    claves = [p[0] for p in posiciones]
    comprobar('registro: ninguna clave se repite', len(set(claves)) == len(claves), claves)
    for clave, clase, desde, valores in posiciones:
        letras = list(valores.values())
        comprobar(f'registro: {clave} usa letras del alfabeto, una por valor', set(letras) <= set(alfabeto) and
                  len(set(letras)) == len(letras), valores)
        comprobar(f'registro: {clave} es hecho o estado', clase in ('hecho', 'estado'), clase)
        comprobar(f'registro: {clave} cabe en un capítulo real', desde >= 3, desde)
    desdes = [p[2] for p in posiciones]
    comprobar('registro: las posiciones solo se añaden al final (desde no decrece)', desdes == sorted(desdes), desdes)
    verdad = posiciones[0]
    comprobar('registro: la posición 1 es la Verdad, 0-6', verdad[0] == 'verdad' and sorted(verdad[3]) == list('0123456'), verdad)
    orden_letras = [verdad[3][str(n)] for n in range(7)]
    comprobar('registro: la Verdad no va en orden alfabético (M-11)', orden_letras != sorted(orden_letras) and
              orden_letras != sorted(orden_letras, reverse=True), orden_letras)
    for palabra in PROHIBIDAS:
        comprobar(f'registro: «{palabra}» no se puede formar', not set(palabra) <= set(alfabeto), palabra)
    for cap, lista in longitudes.items():
        n = int(cap[3:])
        comprobar(f'longitudes {cap}: de la más antigua a la actual, sin repetir', lista == sorted(set(lista)), lista)
        actual = sum(1 for p in posiciones if p[2] <= n) + 1
        comprobar(f'longitudes {cap}: la actual es el número de posiciones + el control ({actual})', lista[-1] == actual, lista)


def estaticas():
    t = tablas()
    comprobar('hay tablas cap2, cap3, cap4 y afinidad', {'cap2', 'cap3', 'cap4', 'afinidad'} <= set(t), sorted(t))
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
    estaticas_registro()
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
# Registro de ejemplo (cap. 3, 15 posiciones) y variantes
REG_A = {'verdad': 1, 'cuchillo': 'usado', 'dibujo': 'si', 'encuentro_cap2': 'si', 'herida_cap2': 'no',
         'cuchillo_cap2': 'utilizado', 'cheshire_cap2': 'sin_encuentro', 'salida_cap3': 'patio',
         'acertijo_cap3': 'preguntado', 'deportista_cap3': 'sin_ayudar', 'justin_cap3': 'cola',
         'expedientes_cap3': 'leidos', 'cheshire_hall_cap3': 'no', 'habitacion_207_cap3': 'explorada',
         'escalera_cap3': 'visitada'}
REG_B = {'verdad': 0, 'cuchillo': 'nunca', 'dibujo': 'no', 'encuentro_cap2': 'desconocido',
         'herida_cap2': 'desconocido', 'cuchillo_cap2': 'desconocido', 'cheshire_cap2': 'desconocido',
         'salida_cap3': 'puerta', 'acertijo_cap3': 'sin_encontrar', 'deportista_cap3': 'sin_ayudar',
         'justin_cap3': 'sin_visitar', 'expedientes_cap3': 'sin_leer', 'cheshire_hall_cap3': 'se_fue',
         'habitacion_207_cap3': 'sin_explorar', 'escalera_cap3': 'sin_visitar'}
# Registro de ejemplo del cap. 4 (20 posiciones): el del cap. 3 más las posiciones 16-20 (T-180)
REG_A4 = dict(REG_A, verdad=2, dibujo='dado', valla_cap4='inicio', discusion_cap4='no', charlas_cap4=3,
              mirador_cap4='visitado', sombra_cap4='ataque_cheshire')
REG_B4 = dict(REG_B, escalera_cap3='desconocido', dibujo='negado', valla_cap4='sin_encuentro', discusion_cap4='si',
              charlas_cap4=0, mirador_cap4='sin_visitar', sombra_cap4='persecucion')
CASOS = []  # (id, capítulo, entrada, resultado, erróneos, afinidad, cordura, verdad, registro esperado o None)
SECUENCIA = [('int-1', 'FOO', 1), ('int-2', 'BAR', 2), ('int-3', 'BAZ', 3), ('int-4', 'QUX', 3), ('int-5', '', 3),
             ('int-6', 'KNIFE', 3)]
FILAS_CAP3 = {}
PALABRA_TRAMO = {}
AFINIDADES = [0, 24, 25, 26, 50, 51, 74, 75, 100]
LOTE = 8
TRAMO_INICIO = lambda a: 25 if a <= 25 else 40 if a <= 50 else 60 if a < 75 else 75  # noqa: E731
GENERADOS = {}  # id -> (registro dict, palabra, afinidad, cordura)


def n_cap3(posiciones):
    return sum(1 for p in posiciones if p[2] <= 3)


def linea_registro(valores, posiciones):
    return '|'.join(str(valores.get(p[0], 'desconocido')) for p in posiciones)


def preparar_casos():
    posiciones, alf, _l = registro()
    CASOS.clear()
    cod = lambda reg, c, a, hasta=None: codificar(reg, posiciones, c, a, alf, hasta)  # noqa: E731
    n3 = n_cap3(posiciones)
    ra = cod(REG_A, '2', 'SNOW', n3)
    rb = cod(REG_B, '4', 'FOG', n3)
    ra4 = cod(REG_A4, '1', 'RAIN')
    a4_lin = linea_registro(REG_A4, posiciones)
    otro = alf[(alf.index(ra[-1]) + 1) % len(alf)]
    invalida = next(ch for ch in alf if ch not in posiciones[2][3].values())
    malo3 = ra[:2] + invalida + ra[3:-1]                 # una letra del alfabeto que no vale en la posición 3 (dibujo)
    malo3 += control(malo3, '2', 'SNOW', alf)
    a_lin, b_lin = linea_registro(REG_A, posiciones), linea_registro(REG_B, posiciones)
    r12 = cod(REG_A, '1', 'RAIN', 11)
    v14 = {k: v for k, v in list(REG_A.items())[:14]}   # versión del cap. 3 sin la escalera (antes de T-163)
    r14 = cod(v14, '2', 'SNOW', 14)
    v14_lin = linea_registro(v14, posiciones)
    base = [
        ('vacio', 3, '', 'vacio', '', None, None, None, None),
        ('blancos', 3, '   ', 'vacio', '', None, None, None, None),
        ('minusculas', 3, ' my-way ', 'valido', '', 40, 4, 0, None),
        ('espacios', 3, 'kn ife', 'valido', '', 55, 4, 0, None),
        ('palabra-mala', 3, 'FOO', 'erroneo', '1', None, None, None, None),
        ('my-way-separado', 3, 'MY_WAY', 'sobrante', '', None, None, None, None),
        ('guion-final', 3, 'KNIFE_', 'sobrante', '', None, None, None, None),
        ('guion-inicial', 3, '_KNIFE', 'sobrante', '', None, None, None, None),
        ('solo-guion', 3, '_', 'sobrante', '', None, None, None, None),
        ('cap4-en-cap3', 3, f'MARKS_{ra}_2_SNOW', 'sobrante', '', None, None, None, None),
        ('cap4-valido', 4, f'MARKS_{ra}_2_SNOW', 'valido', '', 75, 2, 1, a_lin),
        ('cap4-minusculas', 4, f' marks_{ra.lower()}_2_snow ', 'valido', '', 75, 2, 1, a_lin),
        ('cap4-desconocidos', 4, f'UNARMED_{rb}_4_FOG', 'valido', '', 40, 4, 0, b_lin),
        ('cap4-version-14', 4, f'MARKS_{r14}_2_SNOW', 'valido', '', 75, 2, 1, v14_lin),
        ('cap4-cadena-antigua', 4, 'KNIFE_SOUVENIRS_2_SNOW', 'incompleto', '', None, None, None, None),
        ('cap4-antiguo', 4, 'KNIFE', 'incompleto', '', None, None, None, None),
        ('cap4-sin-afinidad', 4, f'MARKS_{ra}_2', 'incompleto', '', None, None, None, None),
        ('cap4-sobra', 4, f'MARKS_{ra}_2_SNOW_X', 'sobrante', '', None, None, None, None),
        ('cap4-registro-corto', 4, f'MARKS_{ra[2:]}_2_SNOW', 'incompleto', '', None, None, None, None),
        ('cap4-registro-vacio', 4, 'MARKS__2_SNOW', 'incompleto', '', None, None, None, None),
        ('cap4-registro-largo', 4, f'MARKS_{ra}C_2_SNOW', 'sobrante', '', None, None, None, None),
        ('cap4-palabra-mala', 4, f'FOO_{ra}_2_SNOW', 'erroneo', '1', None, None, None, None),
        ('cap4-palabra-cap2', 4, f'KNIFE_{ra}_2_SNOW', 'erroneo', '1', None, None, None, None),
        ('cap4-control', 4, f'MARKS_{ra[:-1] + otro}_2_SNOW', 'erroneo', '2', None, None, None, None),
        ('cap4-caracter-malo', 4, f'MARKS_{malo3}_2_SNOW', 'erroneo', '2', None, None, None, None),
        ('cap4-vocal', 4, f'MARKS_A{ra[1:]}_2_SNOW', 'erroneo', '2', None, None, None, None),
        ('cap4-cordura-cambiada', 4, f'MARKS_{ra}_3_SNOW', 'erroneo', '2', None, None, None, None),
        ('cap4-afinidad-cambiada', 4, f'MARKS_{ra}_2_RAIN', 'erroneo', '2', None, None, None, None),
        ('cap4-cordura-5', 4, f'MARKS_{ra}_5_SNOW', 'erroneo', '3', None, None, None, None),
        ('cap4-cordura-0', 4, f'MARKS_{ra}_0_SNOW', 'erroneo', '3', None, None, None, None),
        ('cap4-afinidad-mala', 4, f'MARKS_{ra}_2_ALIADA', 'erroneo', '4', None, None, None, None),
        ('cap4-orden-cambiado', 4, f'MARKS_{ra}_SNOW_2', 'erroneo', '3,4', None, None, None, None),
        ('cap5-valido', 5, f'CLAWS_{ra4}_1_RAIN', 'valido', '', 25, 1, 2, a4_lin),
        ('cap5-registro-cap3', 5, f'CLAWS_{cod(REG_A, "1", "RAIN", n3)}_1_RAIN', 'incompleto', '', None, None, None, None),
        ('cap5-longitud-sin-version', 5, f'CLAWS_{r12}_1_RAIN', 'incompleto', '', None, None, None, None),
        ('cap5-palabra-cap3', 5, f'MARKS_{ra4}_1_RAIN', 'erroneo', '1', None, None, None, None),
    ]
    CASOS.extend(base)
    for palabra, (afi, cor) in ESPERADO_CAP3.items():
        CASOS.append(('antiguo-' + palabra, 3, palabra, 'valido', '', afi, cor, 0, None))


def dm_harlowe(texto_dm):
    return '(dm:' + texto_dm + ')'


def dm_valores(valores):
    return '(dm:' + ','.join(f'"{k}",' + (str(v) if isinstance(v, int) else f'"{v}"') for k, v in valores.items()) + ')'


def casos_twee():
    global FILAS_CAP3, PALABRA_TRAMO
    FILAS_CAP3 = tablas()['cap3']
    PALABRA_TRAMO = {tramo: p for p, tramo in tablas()['afinidad'].items()}
    preparar_casos()
    filas = []
    # la secuencia de intentos va primero: tiene que caer entera en el mismo lote
    for (i, entrada, _n) in SECUENCIA:
        filas.append(f'(dm:"tipo","comprobar","id","{i}","capitulo",3,"entrada","{entrada}","reiniciar",{"true" if i == "int-1" else "false"})')
    for (i, cap, entrada, *_r) in CASOS:
        filas.append(f'(dm:"tipo","comprobar","id","{i}","capitulo",{cap},"entrada","{entrada}","reiniciar",true)')
    # Ida y vuelta con registro: todas las palabras del cap. 3, los bordes de cada tramo y las 4 corduras
    palabras = list(FILAS_CAP3)
    combinaciones = [(palabras[0], a, i % 4 + 1) for i, a in enumerate(AFINIDADES)]
    combinaciones += [(p, AFINIDADES[i % len(AFINIDADES)], i % 4 + 1) for i, p in enumerate(palabras[1:])]
    GENERADOS.clear()
    for n, (palabra, afi, cor) in enumerate(combinaciones):
        reg = dict(REG_A if n % 2 else REG_B)
        reg['verdad'] = int(re.search(r'"fragmentos", (\d)', FILAS_CAP3[palabra]).group(1))
        clave = f'gen-{palabra}-{afi}-{cor}'
        GENERADOS[clave] = (reg, palabra, afi, cor, 3)
        filas.append(f'(dm:"tipo","generar","id","{clave}","capitulo",3,"previa","KNIFE","afinidad",{afi},"cordura",{cor},'
                     f'"decisiones",(dm:"palabra",{dm_harlowe(FILAS_CAP3[palabra])},"registro",{dm_valores(reg)}))')
    # Cap. 4 (T-180): todas sus palabras, entrando con un código válido del cap. 3 y releyendo en el cap. 5
    posiciones, alf, _l = registro()
    previa4 = f'MARKS_{codificar(REG_A, posiciones, "2", "SNOW", alf, n_cap3(posiciones))}_2_SNOW'
    for n, (palabra, texto) in enumerate(tablas()['cap4'].items()):
        dec = decisiones(texto)
        reg = dict(REG_A4 if n % 2 else REG_B4, dibujo=dec['dibujo'])
        reg['sombra_cap4'] = ('ataque_cheshire' if n % 4 == 1 else 'persecucion') if dec['ataque'] == 'si' else ('no_salio' if n % 4 == 0 else 'a_tiempo')
        afi, cor = AFINIDADES[n % len(AFINIDADES)], n % 4 + 1
        clave = f'gen4-{palabra}-{afi}-{cor}'
        GENERADOS[clave] = (reg, palabra, afi, cor, 4)
        filas.append(f'(dm:"tipo","generar","id","{clave}","capitulo",4,"previa","{previa4}","afinidad",{afi},"cordura",{cor},'
                     f'"decisiones",(dm:"palabra",{dm_harlowe(texto)},"registro",{dm_valores(reg)}))')
    sin_salida = {k: v for k, v in REG_A.items() if k != 'salida_cap3'}
    filas.append(f'(dm:"tipo","generar","id","err-falta-posicion","capitulo",3,"previa","KNIFE","afinidad",50,"cordura",4,'
                 f'"decisiones",(dm:"palabra",{dm_harlowe(FILAS_CAP3["MARKS"])},"registro",{dm_valores(sin_salida)}))')
    mal_valor = dict(REG_A, salida_cap3='ventana')
    filas.append(f'(dm:"tipo","generar","id","err-valor","capitulo",3,"previa","KNIFE","afinidad",50,"cordura",4,'
                 f'"decisiones",(dm:"palabra",{dm_harlowe(FILAS_CAP3["MARKS"])},"registro",{dm_valores(mal_valor)}))')
    filas.append('(dm:"tipo","generar","id","err-palabra","capitulo",3,"previa","KNIFE","afinidad",50,"cordura",4,'
                 f'"decisiones",(dm:"palabra",(dm:"fragmentos",9),"registro",{dm_valores(REG_A)}))')
    cap2 = tablas()['cap2']
    filas.append(f'(dm:"tipo","generar2","id","cap2-HELP","decisiones",{dm_harlowe(cap2["HELP"])})')
    # Harlowe tarda de forma cuadrática con muchos casos en un mismo pasaje: se reparten en lotes (una página cada uno)
    return [':: Casos [startup]\n{\n(set:$casos to (a:\n' + ',\n'.join(filas[i:i + LOTE]) + '))\n}\n'
            for i in range(0, len(filas), LOTE)]


def ejecutar():
    from playwright.sync_api import sync_playwright
    texto, errores = '', []
    env = dict(os.environ, TWEEGO_PATH=os.environ.get('TWEEGO_PATH', os.path.join(RAIZ, 'tools', 'storyformats')))
    lotes = casos_twee()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        nav = pw.chromium.launch()
        pag = nav.new_page()
        for n, lote in enumerate(lotes):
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
                                  "document.querySelector('tw-passage').innerText.includes('FIN-PRUEBAS')", timeout=120000)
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
    posiciones, alf, _l = registro()

    # comprobar: resultado;erroneos;sin_estado;intentos;afinidad;cordura;verdad;heredado;registro
    for (i, _cap, entrada, res, malos, afi, cor, ver, reg) in CASOS:
        r = lineas.get(i)
        if r is None:
            comprobar(f'{i}: hay resultado', False, 'sin línea')
            continue
        obtenido = (r[0], r[1])
        comprobar(f'{i}: «{entrada}» -> {res} {malos}'.rstrip(), obtenido == (res, malos), obtenido)
        if afi is not None:
            comprobar(f'{i}: afinidad {afi}, cordura {cor}, verdad {ver}', r[4:7] == [str(afi), str(cor), str(ver)], r[4:7])
            if reg is not None:
                comprobar(f'{i}: registro leído', r[8] == reg, (r[8], reg))
        else:
            comprobar(f'{i}: un código no válido no toca $estado', r[4] == '-', r[4:])
    comprobar('UNKNOWN es válido sin estado (D-02)', lineas.get('antiguo-UNKNOWN', [''] * 3)[2] == 'true')
    comprobar('KNIFE no es «sin estado»', lineas.get('antiguo-KNIFE', [''] * 3)[2] == 'false')
    for (i, _e, n) in SECUENCIA:
        comprobar(f'{i}: intentos = {n}', lineas.get(i, [''] * 4)[3] == str(n), lineas.get(i))

    # generar: final;resultado al leerlo en el cap. 4;afinidad;cordura;verdad;heredado;registro
    for clave, (reg, palabra, afi, cor, cap) in GENERADOS.items():
        r = lineas.get(clave)
        if r is None:
            comprobar(f'{clave}: hay resultado', False, 'sin línea')
            continue
        tramo = TRAMO_INICIO(int(afi))
        a = PALABRA_TRAMO[{25: 'hostil', 40: 'recelosa', 60: 'complice', 75: 'aliada'}[tramo]]
        hasta = n_cap3(posiciones) if cap == 3 else None
        esperado = f'{palabra}_{codificar(reg, posiciones, str(cor), a, alf, hasta)}_{cor}_{a}'
        comprobar(f'{clave}: genera {esperado}', r[0] == esperado, r[0])
        comprobar(f'{clave}: se vuelve a leer en el cap. {cap + 1} con el mismo estado',
                  r[1:7] == ['valido', str(tramo), str(cor), str(reg['verdad']), f'cap{cap}', linea_registro(reg, posiciones)], r[1:7])
    comprobar('se prueban todas las palabras del cap. 3', sum(1 for g in GENERADOS.values() if g[4] == 3) >= len(FILAS_CAP3), len(GENERADOS))
    comprobar('se prueban todas las palabras del cap. 4', sum(1 for g in GENERADOS.values() if g[4] == 4) >= len(tablas()['cap4']), len(GENERADOS))
    for clave in ('err-falta-posicion', 'err-valor', 'err-palabra'):
        comprobar(f'{clave}: código vacío', lineas.get(clave, ['x'])[0] == '', lineas.get(clave))
    comprobar('cap. 2: generar da solo la palabra (HELP)', lineas.get('cap2-HELP') == ['HELP'], lineas.get('cap2-HELP'))


if __name__ == '__main__':
    estaticas()
    if '--estatico' not in sys.argv:
        ejecutar()
    print('\nTodo correcto.' if not fallos else f'\n{fallos} fallo(s).')
    sys.exit(1 if fallos else 0)
