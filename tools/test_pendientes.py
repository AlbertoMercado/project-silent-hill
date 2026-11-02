#!/usr/bin/env python3
"""Pruebas de tools/pendientes.py (triaje). Uso: python3 tools/test_pendientes.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pendientes as pe  # noqa: E402

ROLES = pe.roles_validos()
fallos = 0


def comprobar(nombre, condicion, detalle=''):
    global fallos
    print(('ok    ' if condicion else 'FALLA ') + nombre + ('' if condicion else f'  -> {detalle}'))
    fallos += 0 if condicion else 1


def tabla(*filas):
    return '| id | rol | tarea | bloquea a | estado |\n|---|---|---|---|---|\n' + '\n'.join(
        '| ' + ' | '.join(f) + ' |' for f in filas)


def orden(*filas):
    tareas, errores = pe.leer(tabla(*filas))
    assert not pe.validar(tareas, errores, ROLES), pe.validar(tareas, errores, ROLES)
    libres, bloqueadas = pe.priorizar(tareas)
    return [t['id'] for t in libres], [t['id'] for t, _ in bloqueadas]


# 1. Dependencias: canon antes que capítulo, ficha, redacción, implementación
libres, _ = orden(('T-001', 'implementacion', 'a', '—', 'abierta'),
                  ('T-002', 'generacion-pasaje', 'b', '—', 'abierta'),
                  ('T-003', 'diseno-capitulos', 'c', '—', 'abierta'),
                  ('T-004', 'diseno-narrativo', 'd', '—', 'abierta'),
                  ('T-005', 'preparacion-pasaje', 'e', '—', 'abierta'))
comprobar('orden canon > capítulo > ficha > redacción > implementación', libres == ['T-004', 'T-003', 'T-005', 'T-002', 'T-001'], libres)

# 2. Test roto va primero, sea del rol que sea
libres, _ = orden(('T-001', 'diseno-narrativo', 'canon', '—', 'abierta'),
                  ('T-002', 'arquitectura', 'El TEST ROTO del cap 2', '—', 'abierta'))
comprobar('test roto primero', libres[0] == 'T-002', libres)

# 3. Bloqueo por columna «bloquea a» y por «bloqueada (T-x)»
libres, bloq = orden(('T-001', 'diseno-narrativo', 'canon', 'T-002', 'abierta'),
                     ('T-002', 'diseno-capitulos', 'diseño', '—', 'bloqueada (T-001)'))
comprobar('bloqueada no aparece como disponible', libres == ['T-001'] and bloq == ['T-002'], (libres, bloq))

# 4. Al cerrar el bloqueador, la bloqueada queda disponible
libres, bloq = orden(('T-001', 'diseno-narrativo', 'canon', 'T-002', 'hecha'),
                     ('T-002', 'diseno-capitulos', 'diseño', '—', 'bloqueada (T-001)'))
comprobar('se desbloquea al cerrar el bloqueador', libres == ['T-002'] and bloq == [], (libres, bloq))

# 5. A igual fase, primero la que desbloquea más; luego la más antigua
libres, _ = orden(('T-001', 'arquitectura', 'sin dependientes', '—', 'abierta'),
                  ('T-002', 'arquitectura', 'desbloquea', 'T-003', 'abierta'),
                  ('T-003', 'implementacion', 'x', '—', 'bloqueada (T-002)'),
                  ('T-004', 'arquitectura', 'otra sin dependientes', '—', 'abierta'))
comprobar('desempate: desbloquea más, luego más antigua', libres == ['T-002', 'T-001', 'T-004'], libres)

# 6. «en curso» antes que «abierta» en la misma situación
libres, _ = orden(('T-001', 'diseno-narrativo', 'a', '—', 'abierta'),
                  ('T-002', 'diseno-narrativo', 'b', '—', 'en curso'))
comprobar('en curso primero', libres == ['T-002', 'T-001'], libres)

# 7. Validación: errores de formato
def errores_de(*filas):
    tareas, e = pe.leer(tabla(*filas))
    return pe.validar(tareas, e, ROLES)


comprobar('detecta rol desconocido', any('rol desconocido' in e for e in errores_de(('T-001', 'jefe', 'a', '—', 'abierta'))))
comprobar('detecta estado no válido', any('no válido' in e for e in errores_de(('T-001', 'autor', 'a', '—', 'pendiente'))))
comprobar('detecta id repetido', any('repetido' in e for e in errores_de(('T-001', 'autor', 'a', '—', 'abierta'), ('T-001', 'autor', 'b', '—', 'abierta'))))
comprobar('detecta referencia a tarea inexistente', any('T-009' in e for e in errores_de(('T-001', 'autor', 'a', 'T-009', 'abierta'))))
_, e = pe.leer('| T-001 | autor | solo tres columnas |')
comprobar('detecta columnas de menos', bool(e), e)

# 8. El pendientes.md real es válido y recomienda T-001
with open(os.path.join(pe.ROOT, 'pendientes.md'), encoding='utf-8') as fh:
    tareas, e = pe.leer(fh.read())
comprobar('pendientes.md real es válido', not pe.validar(tareas, e, ROLES), pe.validar(tareas, e, ROLES))

print(f'\n{"TODO CORRECTO" if not fallos else str(fallos) + " FALLO(S)"}')
sys.exit(1 if fallos else 0)
