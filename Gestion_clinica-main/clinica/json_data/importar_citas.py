import json
from django.db import transaction
from clinica.models import Cita, Paciente, Doctor

def importar_citas(file):
    try:
        # Cargar el archivo JSON
        datos = json.load(file)

        # Validar que los datos sean una lista
        if not isinstance(datos, list):
            print("Error: El archivo JSON debe contener una lista de citas.")
            return False

        # Usar transacción para mantener la consistencia
        with transaction.atomic():
            citas_creadas = 0
            citas_omitidas = 0

            for dato in datos:
                # Validar que cada cita tenga los campos requeridos
                if not all(key in dato for key in ['paciente', 'doctor', 'fecha', 'motivo']):
                    print(f"Error: Faltan campos requeridos en la cita: {dato}")
                    continue

                # Verificar si el paciente y el doctor existen en la base de datos
                try:
                    paciente = Paciente.objects.get(cedula=dato['paciente'])
                except Paciente.DoesNotExist:
                    print(f"Error: El paciente con cédula {dato['paciente']} no existe.")
                    citas_omitidas += 1
                    continue

                try:
                    doctor = Doctor.objects.get(cedula=dato['doctor'])
                except Doctor.DoesNotExist:
                    print(f"Error: El doctor con cédula {dato['doctor']} no existe.")
                    citas_omitidas += 1
                    continue

                # Crear la cita
                try:
                    Cita.objects.create(
                        paciente=paciente,
                        doctor=doctor,
                        fecha=dato['fecha'],
                        motivo=dato['motivo']
                    )
                    citas_creadas += 1
                except Exception as e:
                    print(f"Error al crear cita para el paciente {paciente.nombre} con el doctor {doctor.nombre}: {str(e)}")

            print(f"Importación completada:")
            print(f"- Citas creadas: {citas_creadas}")
            print(f"- Citas omitidas (por errores de paciente/doctor): {citas_omitidas}")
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
