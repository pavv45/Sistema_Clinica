import json
from clinica.models import Especialidad

def exportar_especialidades():
    datos = []

    for especialidad in Especialidad.objects.all():
        datos.append({
            'nombre': especialidad.nombre,
        })

    with open('especialidades.json', 'w', encoding='utf-8') as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)

    print("Especialidades exportadas a especialidades.json")
