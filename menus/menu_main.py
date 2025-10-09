from utils import read_json,clear, pause
from menus.menu_coordinator import coordinator_menu
from menus.menu_trainer import trainer_menu
from menus.menu_camper import camper_menu
from handlers.simple_rejected import rejected_menu




def show_main_menu(user):
    while True:
        clear()
        print('=== SISTEMA SIMPLE - MENU PRINCIPAL ===')
        print('1) Coordinador')
        print('2) Trainer')
        print('3) Camper')
        print('4) TEST TRAINER')
        print('0) Salir')
        choice = input('\nEscoja una opción: ').strip()
        if choice == '1':
            coordinator_menu()
        elif choice == '2':
            trainer_menu(user)
        elif choice == '3':
            camper_menu(user['username'])
        elif choice == '4':
            rutas = read_json('rutas.json')
            salones = read_json('classrooms.json')
            trainer = read_json('trainers.json')
            print("-----REPORTE TRAINERS-----")
            for i, t in enumerate(trainer, 1):
                print(f"\n{i}) Nombre: {t.get('name')}")
            for i, r in enumerate(rutas, 1):
                print(f"{i}) {r.get('code')} - {r.get('title')} | Inicio: {r.get('start')} | Fin: {r.get('end')} | Formal: {r.get('formal')} | Bases: {', '.join(r.get('databases', []))} | Backend: {r.get('backend')}")
            for i, cls in enumerate(salones, 1):
                print(f"\n{i}) Nombre: {cls.get('name')}")
                print(f"   Capacidad: {cls.get('capacity')}")
            for sched in ['mañana', 'tarde', 'noche']:
                count = len(cls['schedules'][sched])
                print(f"   {sched.capitalize()}: {count} alumnos")    
                pause()
        elif choice == '0':
            while True:
                clear()
                print('¿Desea volver al menú principal o salir del programa?')
                print('1) Volver')
                print('2) Salir')
                op = input('\nElija: ').strip()
                if op == '1':
                    break
                elif op == '2':
                    print('\nSaliendo...')
                    exit(0)
                else:
                    print('\nOpción inválida.')
                    pause()
        else:
            print('\nOpción inválida.')
            pause()
