from utils import clear, pause
from handlers.simple_trainers import get_trainer_by_username, quick_status

def trainer_menu(user):
    while True:
        clear()
        print('--- Menu Trainer ---')
        print('1) Ver listados rápidos')
        print('2) Salir')
        print('0) Volver')
        op = input('\nElija: ').strip()
        if op == '1':
            trainer = get_trainer_by_username(user['username'])
            if trainer:
                quick_status(trainer)
            else:
                print('\nTrainer no encontrado.')
            pause()
        elif op == '0':
            break
        elif op == '2':
            print('\nSaliendo...')
            exit(0)
        else:
            print('\nOpción inválida.')
            pause()
