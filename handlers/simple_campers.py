from utils import read_json, write_json, clear, pause
from auth import create_user
from handlers.simple_routes import add_route

FILE = 'campers.json'
CLASSROOMS_FILE = 'classrooms.json'
ROUTES_FILE = 'rutas.json'
TRAINERS_FILE = 'trainers.json'


def list_campers():
    items = read_json(FILE)
    if not items:
        print('\nNo hay campistas registrados.')
    else:
        print('\nCampistas:')
        for i, c in enumerate(items, 1):
            route = c.get('route', 'No asignada')
            classroom = c.get('classroom', 'No asignada')
            schedule = c.get('schedule', 'No asignada')
            print(f"{i}) {c.get('name')} (ID: {c.get('id')}) - Age: {c.get('age')} - Ruta: {route} - Salon: {classroom} - Jornada: {schedule} - Estado: {c.get('status', 'inscrito')} - Nota lógica: {c.get('logic_test_score', 'No asignada')}")


def add_camper():
    data = read_json(FILE)
    name = input('Nombre: ').strip()
    idv = input('ID: ').strip()
    age = input('Edad: ').strip()
    username = name.lower().replace(' ', '')
    password = username
    if create_user(username, password, 'camper'):
        camper = {'id': idv, 'name': name, 'age': age, 'username': username, 'status': 'inscrito'}
        # Assign route
        routes = read_json(ROUTES_FILE)
        if routes:
            print('\nRutas existentes:')
            for i, r in enumerate(routes, 1):
                print(f"{i}) {r.get('code')} - {r.get('title')}")
            print('0) Crear nueva ruta')
            while True:
                try:
                    sel = int(input('Seleccione ruta: ').strip())
                    if sel == 0:
                        add_route()
                        routes = read_json(ROUTES_FILE)
                        route_code = routes[-1]['code']
                        break
                    elif 1 <= sel <= len(routes):
                        route_code = routes[sel - 1]['code']
                        break
                    else:
                        print('Opción inválida.')
                except Exception:
                    print('Entrada inválida.')
        else:
            print('\nNo hay rutas, creando nueva.')
            add_route()
            routes = read_json(ROUTES_FILE)
            route_code = routes[-1]['code']
        camper['route'] = route_code

        # Ask coordinator for schedule
        print('\nSeleccione jornada para el camper:')
        print('1) Mañana')
        print('2) Tarde')
        print('3) Noche')
        while True:
            try:
                sel = int(input('Seleccione jornada: ').strip())
                if sel == 1:
                    chosen_sched = 'mañana'
                    break
                elif sel == 2:
                    chosen_sched = 'tarde'
                    break
                elif sel == 3:
                    chosen_sched = 'noche'
                    break
                else:
                    print('Opción inválida.')
            except Exception:
                print('Entrada inválida.')

        # Assign classroom
        classrooms = read_json(CLASSROOMS_FILE)
        trainers = read_json(TRAINERS_FILE)
        active_trainers = [t for t in trainers if t.get('status') == 'Activo']
        assigned = False
        for cls in classrooms:
            if len(cls['schedules'][chosen_sched]) < cls['capacity']:
                cls['schedules'][chosen_sched].append(idv)
                camper['classroom'] = cls['name']
                camper['schedule'] = chosen_sched
                assigned = True
                break
        if not assigned and len(classrooms) < len(active_trainers):
            # Create new classroom
            new_name = f"Salon{len(classrooms)+1}"
            new_cls = {
                "name": new_name,
                "capacity": 33,
                "schedules": {
                    "mañana": [],
                    "tarde": [],
                    "noche": []
                }
            }
            new_cls['schedules'][chosen_sched].append(idv)
            camper['classroom'] = new_name
            camper['schedule'] = chosen_sched
            classrooms.append(new_cls)
            assigned = True
        if not assigned:
            print('\nNo hay cupo disponible en la jornada seleccionada.')
            return
        write_json(CLASSROOMS_FILE, classrooms)

        data.append(camper)
        write_json(FILE, data)

        print('Ingrese la nota del test de lógica (0-100): ')
        while True:
            try:
                score = int(input().strip())
                if 0 <= score <= 100:
                    camper['logic_test_score'] = score
                    if score > 60:
                        camper['status'] = 'cursando'
                    else:
                        camper['status'] = 'rechazado'
                    break
                else:
                    print('Nota inválida, debe ser entre 0 y 100.')
            except Exception:
                print('Entrada inválida.')
        write_json(FILE, data)

        print(f'\nCampista agregado. Usuario: {username}, Contraseña: {password} - Ruta: {route_code} - Salon: {camper["classroom"]} - Jornada: {camper["schedule"]} - Estado: {camper["status"]}')
    else:
        print('\nError: Usuario ya existe.')


def remove_camper():
    data = read_json(FILE)
    idv = input('ID a eliminar: ').strip()
    classrooms = read_json(CLASSROOMS_FILE)
    found = False
    for cls in classrooms:
        for sched in cls['schedules']:
            if idv in cls['schedules'][sched]:
                cls['schedules'][sched].remove(idv)
                found = True
    new = [c for c in data if c.get('id') != idv]
    if len(new) == len(data):
        print('\nNo se encontró ID.')
    else:
        write_json(FILE, new)
        write_json(CLASSROOMS_FILE, classrooms)
        print('\nCampista eliminado.')


def campers_menu():
    while True:
        clear()
        print('--- Gestión Campistas ---')
        print('1) Listar')
        print('2) Agregar')
        print('3) Eliminar')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            list_campers()
            pause()
        elif op == '2':
            add_camper()
            pause()
        elif op == '3':
            remove_camper()
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
