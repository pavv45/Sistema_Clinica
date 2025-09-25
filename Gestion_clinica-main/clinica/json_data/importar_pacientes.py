import json
from clinica.models import Paciente
from django.db import transaction


def importar_pacientes(file):
    try:
        # Usar el archivo directamente de request.FILES
        # `file` ya es un objeto UploadedFile
        datos = json.load(file)

        # Validar que los datos sean una lista
        if not isinstance(datos, list):
            print("Error: El archivo JSON debe contener una lista de pacientes.")
            return False

        # Usar transacción para mantener consistencia de datos
        with transaction.atomic():
            pacientes_creados = 0
            pacientes_duplicados = 0

            for dato in datos:
                # Validar campos requeridos
                if not all(key in dato for key in ['nombre', 'cedula', 'telefono', 'direccion']):
                    print(f"Error: Faltan campos requeridos en el paciente: {dato}")
                    continue

                # Verificar si el paciente ya existe (por cédula)
                if Paciente.objects.filter(cedula=dato['cedula']).exists():
                    print(f"Paciente con cédula {dato['cedula']} ya existe. Omitiendo...")
                    pacientes_duplicados += 1
                    continue

                try:
                    Paciente.objects.create(
                        nombre=dato['nombre'],
                        cedula=dato['cedula'],
                        telefono=dato['telefono'],
                        direccion=dato['direccion']
                    )
                    pacientes_creados += 1
                except Exception as e:
                    print(f"Error al crear paciente {dato.get('nombre', 'Desconocido')}: {str(e)}")

            print(f"Importación completada:")
            print(f"- Pacientes creados: {pacientes_creados}")
            print(f"- Pacientes duplicados omitidos: {pacientes_duplicados}")
            return True

    except FileNotFoundError:
        print(f"El archivo no existe.")
        return False
    except json.JSONDecodeError:
        print("Error: El archivo no tiene un formato JSON válido.")
        return False
    except Exception as e:
        print(f"Error inesperado: {str(e)}")
        return False
