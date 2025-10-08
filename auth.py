import json
import os
from utils import clear

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
USERS_FILE = os.path.join(DATA_DIR, 'users.json')

def read_users():
    try:
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def write_users(data):
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def login():
    users = read_users()
    while True:
        clear()
        print('=== LOGIN ===')
        username = input('Usuario: ').strip()
        password = input('Contraseña: ').strip()
        for user in users:
            if user['username'] == username and user['password'] == password:
                return user
        print('Usuario o contraseña incorrectos. Intente de nuevo.')
        input('Presione Enter para continuar...')

def create_user(username, password, role):
    users = read_users()
    # Verificar si ya existe
    for u in users:
        if u['username'] == username:
            return False  # Ya existe
    users.append({'username': username, 'password': password, 'role': role})
    write_users(users)
    return True
