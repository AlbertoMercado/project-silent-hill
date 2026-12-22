#!/usr/bin/env python3
"""Pruebas de tools/comparar_dorado.py (diferencias entre dos dorados). Uso: python3 tools/test_comparar_dorado.py"""
import contextlib
import io
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comparar_dorado as cd  # noqa: E402

fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


def pantalla(texto, enlaces=('Seguir',), **variables):
    return {'texto': texto, 'enlaces': list(enlaces), 'vars': variables, 'errores': [], 'entrada': False}


def salida(viejas, nuevas):
    """Lo que imprime el script con dos dorados que solo tienen esos pasos."""
    with tempfile.TemporaryDirectory() as d:
        rutas = []
        for nombre, pasos in (('viejo', viejas), ('nuevo', nuevas)):
            rutas.append(os.path.join(d, nombre + '.json'))
            with open(rutas[-1], 'w', encoding='utf-8') as f:
                json.dump({'inicio': 'a', 'aristas': {}, 'pantallas': {}, 'pasos': pasos}, f)
        s = io.StringIO()
        with contextlib.redirect_stdout(s):
            codigo = cd.main(rutas)
        return codigo, s.getvalue()


# Solo cambia el texto: el mismo cambio en dos pantallas sale una vez, contado
codigo, s = salida({'a': pantalla('Hola\nAdiós', x='1'), 'b': pantalla('Hola\nAdiós', x='2')},
                   {'c': pantalla('Hola\nHasta luego', x='1'), 'd': pantalla('Hola\nHasta luego', x='2')})
comprobar('texto: el cambio sale una vez con ×2', codigo == 0 and s.count('-Adiós') == 1 and '×2' in s, s)
comprobar('texto: cada una con la de sus variables', '== Variables' not in s and '== Enlaces' not in s, s)

# T-203: cambia el estado además del texto (antes: «sin otra vieja» y nada más)
codigo, s = salida({'a': pantalla('Alcance\nPullita', afinidad='70', lugar='mirador'), 'z': pantalla('Lago', afinidad='50')},
                   {'c': pantalla('Alcance', afinidad='75', lugar='mirador'), 'z': pantalla('Lago', afinidad='50')})
comprobar('estado y texto: la variable, con sus dos valores', '×1  afinidad: 70 → 75' in s, s)
comprobar('estado y texto: la línea que desaparece', '-Pullita' in s and '-Alcance' not in s, s)
comprobar('la pantalla que no cambia no sale', 'Lago' not in s and '1 viejas → 1 nuevas (de 2)' in s, s)

# Variables que aparecen o desaparecen, y opciones distintas
_, s = salida({'a': pantalla('Hall', ('Ir', 'Volver'), vieja='1')}, {'b': pantalla('Hall', ('Ir',), nueva='2')})
comprobar('variable que desaparece y variable que aparece', 'vieja: 1 → None' in s and 'nueva: None → 2' in s, s)
comprobar('opciones distintas', "['Ir', 'Volver'] → ['Ir']" in s, s)

# Emparejar: cada nueva con la más parecida, sin repetir pareja
viejas = {'v1': pantalla('Uno\nDos', x='1'), 'v2': pantalla('Tres\nCuatro', x='2')}
nuevas = {'n1': pantalla('Tres\nCuatro', x='3'), 'n2': pantalla('Uno\nDos', x='4')}
comprobar('empareja por parecido, no por orden', cd.emparejar(viejas, nuevas) == {'n1': 'v2', 'n2': 'v1'},
          cd.emparejar(viejas, nuevas))
_, s = salida({'a': pantalla('Uno')}, {'b': pantalla('Uno', x='1'), 'c': pantalla('Nada que ver')})
comprobar('las que sobran se enseñan', '1 nueva(s) y 0 vieja(s)' in s and '+ Nada que ver' in s, s)

print(f'\n{fallos} fallo(s)')
sys.exit(1 if fallos else 0)
