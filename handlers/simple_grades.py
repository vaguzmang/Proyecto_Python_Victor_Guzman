from utils import read_json, write_json, clear, pause

FILE = 'notas.json'


def list_grades():
    data = read_json(FILE)
    if not data:
        print('\nNo hay notas registradas.')
    else:
        print('\nNotas:')
        for i, n in enumerate(data,1):
            print(f"{i}) Campista: {n.get('campista')} - Módulo: {n.get('module')} - Nota: {n.get('grade')}")


def add_grade():
    data = read_json(FILE)
    camp = input('ID campista: ').strip()
    module = input('Módulo: ').strip()
    grade = input('Nota: ').strip()
    data.append({'campista': camp, 'module': module, 'grade': grade})
    write_json(FILE, data)
    print('\nNota registrada.')


def grades_menu():
    while True:
        clear()
        print('--- Gestión Notas ---')
        print('1) Listar')
        print('2) Registrar')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            list_grades()
            pause()
        elif op == '2':
            add_grade()
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
