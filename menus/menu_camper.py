from utils import clear, pause


def camper_menu():
    while True:
        clear()
        print('--- Menu Camper ---')
        print('1) Ver mi información')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            print('\nFuncionalidad simple: ver perfil no implementada todavía.')
            pause()
        elif op == '0':
            break
        else:
            print('\nOpción inválida.')
            pause()
