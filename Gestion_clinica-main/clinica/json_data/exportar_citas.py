import json
from clinica.models import Cita

def exportar_citas():
    datos = []

    for cita in Cita.objects.all():
        datos.append({
            'paciente': cita.paciente.cedula,
            'doctor': cita.doctor.cedula,
            'fecha': str(cita.fecha),
            'motivo': cita.motivo
        })

    with open('citas.json', 'w', encoding='utf-8') as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)

    print("Citas exportadas a citas.json")
