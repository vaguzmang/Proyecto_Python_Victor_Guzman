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
            print(f"{i}) {r.get('code')} - {r.get('title')} | Inicio: {r.get('start')} | Fin: {r.get('end')} | SGBD: {r.get('sgbd')} | Backend: {r.get('backend')}")


def add_route():
    data = read_json(FILE)

    # Módulos fijos que TODOS los estudiantes verán
    fixed_fundamentals = ['Introducción a la algoritmia', 'PSeInt', 'Python']
    fixed_web = ['HTML', 'CSS', 'Bootstrap']

    # Especializaciones disponibles (el coordinador elige UNA)
    # Programación Formal: elegir lenguaje (Java, JavaScript, C#)
    # Bases de datos: contenido fijo
    # Backend: contenido fijo
    especialistas = ['Programación Formal', 'Bases de datos', 'Backend']
    print('\nSeleccione la especialización para la nueva ruta:')
    for idx, esp in enumerate(especialistas, 1):
        print(f"{idx}) {esp}")

    while True:
        try:
            sel = int(input('Opción: ').strip())
            if 1 <= sel <= len(especialistas):
                especializacion = especialistas[sel - 1]
                break
            else:
                print('Opción inválida.')
        except Exception:
            print('Entrada inválida.')

    # Determinar título y contenido de la especialización
    if especializacion == 'Programación Formal':
        langs = ['Java', 'JavaScript', 'C#']
        print('\nSeleccione lenguaje para Programación Formal:')
        for idx, lang in enumerate(langs, 1):
            print(f"{idx}) {lang}")
        while True:
            try:
                lang_choice = int(input('Opción: ').strip())
                if 1 <= lang_choice <= len(langs):
                    title = langs[lang_choice - 1]
                    spec_curriculum = [title]
                    break
                else:
                    print('Opción inválida.')
            except Exception:
                print('Entrada inválida.')
    elif especializacion == 'Bases de datos':
        title = 'Bases de datos'
        spec_curriculum = ['MySQL', 'MongoDB', 'PostgreSQL']
    else:  # Backend
        title = 'Backend'
        spec_curriculum = ['APIs y servicios', 'Autenticación y seguridad', 'Despliegue y CI/CD']

    # Curriculum final combina fundamentos + web + especialización
    curriculum = fixed_fundamentals + fixed_web + spec_curriculum

    # No pedir código; generarlo automáticamente
    code = f"R{len(data) + 1:03d}"

    # Selección de SGBD
    sgbd_opt = ['MySQL', 'PostgreSQL', 'MongoDB']
    print('\nSeleccione SGBD:')
    for i, s in enumerate(sgbd_opt, 1):
        print(f"{i}) {s}")
    while True:
        try:
            s = int(input('Opción: ').strip())
            if 1 <= s <= len(sgbd_opt):
                sgbd = sgbd_opt[s - 1]
                break
            else:
                print('Inválido')
        except Exception:
            print('Inválido')

    # Selección de Backend (opciones numéricas)
    backend_opt = ['NodeJS', 'SpringBoot', 'Netcore', 'Express']
    print('\nSeleccione Backend:')
    for idx, bopt in enumerate(backend_opt, 1):
        print(f"{idx}) {bopt}")
    while True:
        try:
            b = int(input('Opción: ').strip())
            if 1 <= b <= len(backend_opt):
                backend = backend_opt[b - 1]
                break
            else:
                print('Inválido')
        except Exception:
            print('Inválido')

    # Fechas: inicio hoy, fin = inicio + 13 meses
    inicio = date.today()
    fin = _add_months(inicio, 13)
    # El módulo Backend ya se añadió a la lista `curriculum` cuando procede

    nueva = {
        'code': code,
        'title': title,
        'start': inicio.isoformat(),
        'end': fin.isoformat(),
        'sgbd': sgbd,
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
