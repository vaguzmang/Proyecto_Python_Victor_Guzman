from utils import read_json, write_json, clear, pause
from auth import create_user

FILE = 'trainers.json'


def list_trainers():
    items = read_json(FILE)
    if not items:
        print('\nNo hay trainers registrados.')
    else:
        print('\nTrainers:')
        for i, t in enumerate(items, 1):
            print(f"{i}) {t.get('name')} (Doc: {t.get('doc')}) - Estado: {t.get('status','Activo')}")


def add_trainer():
    data = read_json(FILE)
    name = input('Nombre: ').strip()
    doc = input('Documento: ').strip()
    username = name.lower().replace(' ', '')
    password = username
    if create_user(username, password, 'trainer'):
        data.append({'doc': doc, 'name': name, 'status': 'Activo'})
        write_json(FILE, data)
        print(f'\nTrainer agregado. Usuario: {username}, Contraseña: {password}')
    else:
        print('\nError: Usuario ya existe.')


def change_status():
    data = read_json(FILE)
    doc = input('Documento a modificar: ').strip()
    for t in data:
        if t.get('doc') == doc:
            print(f"Estado actual: {t.get('status','Activo')}")
            print('1) Activo')
            print('2) Incapacitado')
            opt = input('Elija: ').strip()
            if opt == '1':
                t['status'] = 'Activo'
            elif opt == '2':
                t['status'] = 'Incapacitado'
            write_json(FILE, data)
            print('\nEstado actualizado.')
            return
    print('\nTrainer no encontrado.')


def trainers_menu():
    while True:
        clear()
        print('--- Gestión Trainers ---')
        print('1) Listar')
        print('2) Agregar')
        print('3) Cambiar estado')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            list_trainers()
            pause()
        elif op == '2':
            add_trainer()
            pause()
        elif op == '3':
            change_status()
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
