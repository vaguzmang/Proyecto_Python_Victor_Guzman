from utils import read_json, clear, pause


def list_campers_report():
    items = read_json('campers.json')
    print('\n--- Reporte de Campers ---')
    if not items:
        print('No hay campistas.')
        return
    for i, c in enumerate(items, 1):
        print(f"\n{i}) Nombre: {c.get('name')}")
        print(f"   ID: {c.get('id')}")
        print(f"   Edad: {c.get('age')}")
        print(f"   Ruta: {c.get('route', 'No asignada')}")
        print(f"   Salon: {c.get('classroom', 'No asignada')}")
        print(f"   Jornada: {c.get('schedule', 'No asignada')}")
        print(f"   Estado: {c.get('status', 'inscrito')}")
        print(f"   Nota lógica: {c.get('logic_test_score', 'No asignada')}")


def list_trainers_report():
    items = read_json('trainers.json')
    print('\n--- Reporte de Trainers ---')
    if not items:
        print('No hay trainers.')
        return
    for i, t in enumerate(items, 1):
        print(f"\n{i}) Nombre: {t.get('name')}")
        print(f"   Doc: {t.get('doc')}")
        print(f"   Estado: {t.get('status', 'Activo')}")


def list_classrooms_report():
    items = read_json('classrooms.json')
    print('\n--- Reporte de Salones ---')
    if not items:
        print('No hay salones.')
        return
    for i, cls in enumerate(items, 1):
        print(f"\n{i}) Nombre: {cls.get('name')}")
        print(f"   Capacidad: {cls.get('capacity')}")
        for sched in ['mañana', 'tarde', 'noche']:
            count = len(cls['schedules'][sched])
            print(f"   {sched.capitalize()}: {count} alumnos")


def complete_report():
    list_campers_report()
    list_trainers_report()
    list_classrooms_report()

def testreport():
    rutas = read_json('rutas.json')
    salones = read_json('classrooms.json')
    trainer = read_json('trainers.json')
    print("-----REPORTE TRAINERS-----")
    print(f"\nlas rutas registradas son {rutas} ")
    print(f"\nLos trainers registrados son {trainer}")
    print(f"Los salones registrados son {salones}")
    


def reports_menu():
    while True:
        clear()
        print('--- Reportes ---')
        print('1) Listar Campers')
        print('2) Listar Trainers')
        print('3) Listar Salones')
        print('4) Reporte Completo')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            list_campers_report()
            pause()
        elif op == '2':
            list_trainers_report()
            pause()
        elif op == '3':
            list_classrooms_report()
            pause()
        elif op == '4':
            complete_report()
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
