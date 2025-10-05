from utils import read_json, write_json, clear, pause

FILE = 'campers.json'


def list_campers():
    items = read_json(FILE)
    if not items:
        print('\nNo hay campistas registrados.')
    else:
        print('\nCampistas:')
        for i, c in enumerate(items, 1):
            print(f"{i}) {c.get('name')} (ID: {c.get('id')}) - Age: {c.get('age')}")


def add_camper():
    data = read_json(FILE)
    name = input('Nombre: ').strip()
    idv = input('ID: ').strip()
    age = input('Edad: ').strip()
    data.append({'id': idv, 'name': name, 'age': age})
    write_json(FILE, data)
    print('\nCampista agregado.')


def remove_camper():
    data = read_json(FILE)
    idv = input('ID a eliminar: ').strip()
    new = [c for c in data if c.get('id') != idv]
    if len(new) == len(data):
        print('\nNo se encontró ID.')
    else:
        write_json(FILE, new)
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
