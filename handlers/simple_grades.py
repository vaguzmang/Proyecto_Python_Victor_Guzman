from utils import read_json, write_json, clear, pause

FILE = 'notas.json'
CONFIG_FILE = 'config.json'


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


def set_passing_grade():
    config = read_json(CONFIG_FILE)
    if not config:
        config = {}
    grade = input('Ingrese la nota de aprobado: ').strip()
    try:
        grade = float(grade)
        config['passing_grade'] = grade
        write_json(CONFIG_FILE, config)
        print(f'\nNota de aprobado establecida en {grade}.')
    except ValueError:
        print('\nNota inválida.')


def grades_menu():
    while True:
        clear()
        print('--- Gestión Notas ---')
        print('1) Listar')
        print('2) Registrar')
        print('3) Establecer nota de aprobado')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            list_grades()
            pause()
        elif op == '2':
            add_grade()
            pause()
        elif op == '3':
            set_passing_grade()
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
