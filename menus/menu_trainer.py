from utils import clear, pause


def trainer_menu():
    while True:
        clear()
        print('--- Menu Trainer ---')
        print('1) Ver listados rápidos')
        print('2) Salir')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            print('\nFuncionalidad de ver listados aún simple.')
            pause()
        elif op == '0':
            break
        elif op == '2':
            print('\nSaliendo...')
            exit(0)
        else:
            print('\nOpción inválida.')
            pause()
