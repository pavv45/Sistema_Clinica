import json
from clinica.models import Especialidad
from django.db import transaction

def importar_especialidades(file):
    try:
        # Usar el archivo cargado desde request.FILES
        datos = json.load(file)

        # Validar que los datos sean una lista
        if not isinstance(datos, list):
            print("Error: El archivo JSON debe contener una lista de especialidades.")
            return False

        # Usar transacción para mantener la consistencia
        with transaction.atomic():
            especialidades_creadas = 0
            especialidades_duplicadas = 0

            for dato in datos:
                # Validar que cada especialidad tenga el campo 'nombre'
                if 'nombre' not in dato:
                    print(f"Error: Faltando el campo 'nombre' en la especialidad {dato}")
                    continue

                # Verificar si la especialidad ya existe
                if Especialidad.objects.filter(nombre=dato['nombre']).exists():
                    print(f"Especialidad '{dato['nombre']}' ya existe. Omitiendo...")
                    especialidades_duplicadas += 1
                    continue

                # Crear la especialidad
                try:
                    Especialidad.objects.create(nombre=dato['nombre'])
                    especialidades_creadas += 1
                except Exception as e:
                    print(f"Error al crear la especialidad {dato.get('nombre', 'Desconocido')}: {str(e)}")

            print(f"Importación completada:")
            print(f"- Especialidades creadas: {especialidades_creadas}")
            print(f"- Especialidades duplicadas omitidas: {especialidades_duplicadas}")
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
