import json
from clinica.models import Doctor

def exportar_doctores():
    datos = []

    for doctor in Doctor.objects.all():
        datos.append({
            'nombre': doctor.nombre,
            'cedula': doctor.cedula,
            'telefono': doctor.telefono,
            'especialidad': doctor.especialidad.nombre
        })

    with open('doctores.json', 'w', encoding='utf-8') as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)

    print("Doctores exportados a doctores.json")
