from utils import read_json, clear, pause


# def testreport():
#     rutas = read_json('rutas.json')
#     salones = read_json('classrooms.json')
#     trainer = read_json('trainers.json')
#     print("-----REPORTE TRAINERS-----")
#     print(f"\nlas rutas registradas son {rutas} ")
#     print(f"\nLos trainers registrados son {trainer}")
#     print(f"Los salones registrados son {salones}")
#     pause()

def list_rejected():
     config = read_json('config.json')
     passing_grade = config.get('passing_grade', 60)  # default 60
     grades = read_json('notas.json')
     campers = read_json('campers.json')

     # Create a dict of camper id to camper info
     camper_dict = {c['id']: c for c in campers}

     rejected = []
     for grade in grades:
         try:
             g = float(grade['grade'])
             if g < passing_grade:
                 camp_id = grade['campista']
                 camper = camper_dict.get(camp_id)
                 if camper:
                     rejected.append({
                         'camper': camper,
                         'module': grade['module'],
                         'grade': g
                     })
         except ValueError:
             continue  # skip invalid grades
     if not rejected:
         print('\nNo hay campistas rechazados.')
     else:
         print(f'\nCampistas rechazados (nota < {passing_grade}):')
         for i, r in enumerate(rejected, 1):
             camper = r['camper']
             print(f"{i}) Nombre: {camper.get('name')} - ID: {camper.get('id')} - Módulo: {r['module']} - Nota: {r['grade']}")

def testreport():
    clear()
    pause()


def rejected_menu():
    clear()
    list_rejected()
    pause()

def testreport():
    clear()
    testreport()
    pause()
