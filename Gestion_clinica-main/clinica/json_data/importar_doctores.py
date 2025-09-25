import json
from django.db import transaction
from clinica.models import Doctor, Especialidad

def importar_doctores(file):
    try:
        # Cargar el archivo JSON
        datos = json.load(file)

        # Validar que los datos sean una lista
        if not isinstance(datos, list):
            print("Error: El archivo JSON debe contener una lista de doctores.")
            return False

        # Usar transacción para mantener la consistencia
        with transaction.atomic():
            doctores_creados = 0
            doctores_duplicados = 0

            for dato in datos:
                # Validar que cada doctor tenga los campos requeridos
                if not all(key in dato for key in ['nombre', 'cedula', 'telefono', 'especialidad']):
                    print(f"Error: Faltan campos requeridos en el doctor {dato}")
                    continue

                # Verificar si el doctor ya existe (por cédula)
                if Doctor.objects.filter(cedula=dato['cedula']).exists():
                    print(f"Doctor con cédula {dato['cedula']} ya existe. Omitiendo...")
                    doctores_duplicados += 1
                    continue

                # Obtener la especialidad, si no existe se omite
                try:
                    especialidad = Especialidad.objects.get(nombre=dato['especialidad'])
                except Especialidad.DoesNotExist:
                    print(f"Error: La especialidad '{dato['especialidad']}' no existe. Omitiendo doctor {dato['nombre']}.")
                    continue

                # Crear el doctor
                try:
                    Doctor.objects.create(
                        nombre=dato['nombre'],
                        cedula=dato['cedula'],
                        telefono=dato['telefono'],
                        especialidad=especialidad
                    )
                    doctores_creados += 1
                except Exception as e:
                    print(f"Error al crear doctor {dato.get('nombre', 'Desconocido')}: {str(e)}")

            print(f"Importación completada:")
            print(f"- Doctores creados: {doctores_creados}")
            print(f"- Doctores duplicados omitidos: {doctores_duplicados}")
            return True

    except FileNotFoundError:
        print("El archivo no existe.")
        return False
    except json.JSONDecodeError:
        print("Error: El archivo no tiene un formato JSON válido.")
        return False
    except Exception as e:
        print(f"Error inesperado: {str(e)}")
        return False
