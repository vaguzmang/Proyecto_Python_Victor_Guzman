from utils import clear, pause
from handlers.simple_campers import campers_menu
from handlers.simple_trainers import trainers_menu
from handlers.simple_routes import routes_menu
from handlers.simple_enrolls import enrolls_menu
from handlers.simple_grades import grades_menu
from handlers.simple_reports import reports_menu
from handlers.simple_reports import testreport



def coordinator_menu():
    while True:
        clear()
        print('--- Menu Coordinador ---')
        print('1) Gestionar Campers')
        print('2) Gestionar Trainers')
        print('3) Gestionar Rutas')
        print('4) Gestionar Matrículas')
        print('5) Gestionar Notas')
        print('6) Reportes')
        print('7) Salir')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            campers_menu()
        elif op == '2':
            trainers_menu()
        elif op == '3':
            routes_menu()
        elif op == '4':
            enrolls_menu()
        elif op == '5':
            grades_menu()
        elif op == '6':
            reports_menu()
        elif op == '0':
            break
        elif op == '7':
            print('\nSaliendo...')
            exit(0)
        else:
            print('\nOpción inválida.')
            pause()
