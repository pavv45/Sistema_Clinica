import json
from clinica.models import Paciente

def exportar_pacientes():
    datos = []
    for paciente in Paciente.objects.all():
        datos.append({
            'nombre': paciente.nombre,
            'cedula': paciente.cedula,
            'telefono': paciente.telefono,
            'direccion': paciente.direccion,
        })

    with open('pacientes.json', 'w', encoding='utf-8') as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)

    print("Pacientes exportados a pacientes.json")
