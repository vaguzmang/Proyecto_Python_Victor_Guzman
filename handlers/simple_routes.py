from utils import read_json, write_json, clear, pause
from datetime import date
import calendar

FILE = 'rutas.json'


def _add_months(start_date: date, months: int) -> date:
    # Añade meses manejando cambio de año y días finales de mes
    month = start_date.month - 1 + months
    year = start_date.year + month // 12
    month = month % 12 + 1
    day = min(start_date.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


def list_routes():
    items = read_json(FILE)
    if not items:
        print('\nNo hay rutas registradas.')
    else:
        print('\nRutas:')
        for i, r in enumerate(items, 1):
            print(f"{i}) {r.get('code')} - {r.get('title')} | Inicio: {r.get('start')} | Fin: {r.get('end')} | Formal: {r.get('formal')} | Bases: {', '.join(r.get('databases', []))} | Backend: {r.get('backend')}")


def add_route():
    data = read_json(FILE)

    # Módulos fijos obligatorios
    fixed_fundamentals = ['Introducción a la algoritmia', 'PSeInt', 'Python']
    fixed_web = ['HTML', 'CSS', 'Bootstrap']

    # Selección de Programación Formal: elegir 1 de 3
    formal_opts = ['Java', 'JavaScript', 'C#']
    print('\nSeleccione Programación Formal (1 opción):')
    for idx, opt in enumerate(formal_opts, 1):
        print(f"{idx}) {opt}")
    while True:
        try:
            sel = int(input('Opción: ').strip())
            if 1 <= sel <= len(formal_opts):
                formal = formal_opts[sel - 1]
                break
            else:
                print('Opción inválida.')
        except Exception:
            print('Entrada inválida.')

    # Selección de Bases de Datos: elegir 2 de 3
    db_opts = ['MySQL', 'MongoDB', 'PostgreSQL']
    print('\nSeleccione Bases de Datos (2 opciones, separadas por coma):')
    for idx, opt in enumerate(db_opts, 1):
        print(f"{idx}) {opt}")
    while True:
        try:
            choices = input('Opciones (ej: 1,2): ').strip().split(',')
            if len(choices) == 2:
                dbs = [db_opts[int(c.strip()) - 1] for c in choices if 1 <= int(c.strip()) <= len(db_opts)]
                if len(dbs) == 2:
                    break
            print('Seleccione exactamente 2 opciones válidas.')
        except Exception:
            print('Entrada inválida.')

    # Selección de Backend: elegir 1 de 4
    backend_opts = ['NodeJS', 'SpringBoot', 'Netcore', 'Express']
    print('\nSeleccione Backend (1 opción):')
    for idx, opt in enumerate(backend_opts, 1):
        print(f"{idx}) {opt}")
    while True:
        try:
            sel = int(input('Opción: ').strip())
            if 1 <= sel <= len(backend_opts):
                backend = backend_opts[sel - 1]
                break
            else:
                print('Opción inválida.')
        except Exception:
            print('Entrada inválida.')

    # Curriculum final: obligatorios + elegidos
    curriculum = fixed_fundamentals + fixed_web + [formal] + dbs + [backend]

    # Código automático
    code = f"R{len(data) + 1:03d}"

    # Título de la ruta (basado en formal)
    title = formal

    # Fechas
    inicio = date.today()
    fin = _add_months(inicio, 13)

    nueva = {
        'code': code,
        'title': title,
        'start': inicio.isoformat(),
        'end': fin.isoformat(),
        'formal': formal,
        'databases': dbs,
        'backend': backend,
        'curriculum': curriculum
    }
    data.append(nueva)
    write_json(FILE, data)
    print(f"\nRuta '{title}' agregada con código {code}. Inicio: {inicio.isoformat()} - Fin: {fin.isoformat()}")


def routes_menu():
    while True:
        clear()
        print('--- Gestión Rutas ---')
        print('1) Listar')
        print('2) Agregar')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            list_routes()
            pause()
        elif op == '2':
            add_route()
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
