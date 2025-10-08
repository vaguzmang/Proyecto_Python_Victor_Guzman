from utils import clear, pause, read_json


def camper_menu(username):
    while True:
        clear()
        print('--- Menu Camper ---')
        print('1) Ver mi información')
        print('2) Salir')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            campers = read_json('campers.json')
            camper = next((c for c in campers if c.get('username') == username), None)
            if camper:
                print(f'\nNombre: {camper["name"]}')
                print(f'ID: {camper["id"]}')
                print(f'Edad: {camper["age"]}')
                print(f'Ruta: {camper.get("route", "No asignada")}')
                print(f'Salón: {camper.get("classroom", "No asignada")}')
                print(f'Jornada: {camper.get("schedule", "No asignada")}')
                print(f'Estado: {camper.get("status", "inscrito")}')
                print(f'Nota lógica: {camper.get("logic_test_score", "No asignada")}')
                # Show subjects
                route_code = camper.get('route')
                if route_code:
                    routes = read_json('rutas.json')
                    route = next((r for r in routes if r['code'] == route_code), None)
                    if route:
                        print('Asignaturas:')
                        for subj in route['curriculum']:
                            print(f'- {subj}')
                    else:
                        print('Ruta no encontrada.')
                else:
                    print('No tiene ruta asignada.')
            else:
                print('\nCampista no encontrado.')
            pause()
        elif op == '0':
            break
        elif op == '2':
            print('\nSaliendo...')
            exit(0)
        else:
            print('\nOpción inválida.')
            pause()
