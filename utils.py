import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

# Simplified helpers for JSON data
def read_json(filename):
    path = os.path.join(DATA_DIR, filename)
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def write_json(filename, data):
    path = os.path.join(DATA_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# Console helpers
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input('\nPresione Enter para continuar...')
