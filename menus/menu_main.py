from utils import clear, pause
from menus.menu_coordinator import coordinator_menu
from menus.menu_trainer import trainer_menu
from menus.menu_camper import camper_menu


def show_main_menu(user):
    while True:
        clear()
        print('=== SISTEMA SIMPLE - MENU PRINCIPAL ===')
        print('1) Coordinador')
        print('2) Trainer')
        print('3) Camper')
        print('0) Salir')
        choice = input('\nEscoja una opción: ').strip()
        if choice == '1':
            coordinator_menu()
        elif choice == '2':
            trainer_menu()
        elif choice == '3':
            camper_menu(user['username'])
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
