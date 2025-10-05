from utils import read_json, write_json, clear, pause

FILE = 'matriculas.json'


def list_enrolls():
    data = read_json(FILE)
    if not data:
        print('\nNo hay matrículas.')
    else:
        print('\nMatrículas:')
        for i, e in enumerate(data,1):
            print(f"{i}) Campista: {e.get('campista')} - Ruta: {e.get('ruta')} - Fecha: {e.get('date')}")


def add_enroll():
    data = read_json(FILE)
    camp = input('ID campista: ').strip()
    route = input('Código ruta: ').strip()
    date = input('Fecha (YYYY-MM-DD): ').strip()
    data.append({'campista': camp, 'ruta': route, 'date': date})
    write_json(FILE, data)
    print('\nMatrícula registrada.')


def enrolls_menu():
    while True:
        clear()
        print('--- Gestión Matrículas ---')
        print('1) Listar')
        print('2) Registrar')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            list_enrolls()
            pause()
        elif op == '2':
            add_enroll()
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
