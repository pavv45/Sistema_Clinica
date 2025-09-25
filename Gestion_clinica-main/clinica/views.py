from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
import json
import os
from django.conf import settings
from .models import Paciente, Doctor, Especialidad, Cita
from .forms import PacienteForm, DoctorForm, EspecialidadForm, CitaForm
from .json_data.exportar_pacientes import exportar_pacientes
from .json_data.exportar_doctores import exportar_doctores
from .json_data.exportar_especialidades import exportar_especialidades
from .json_data.exportar_citas import exportar_citas
from .json_data.importar_pacientes import importar_pacientes
from .json_data.importar_doctores import importar_doctores
from .json_data.importar_especialidades import importar_especialidades
from .json_data.importar_citas import importar_citas
from django.contrib import messages

def inicio(request):
    return render(request, 'clinica/inicio.html')

# -------------------- PACIENTE --------------------
def lista_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'clinica/lista_pacientes.html', {'pacientes': pacientes})

def crear_paciente(request):
    form = PacienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_pacientes')
    return render(request, 'clinica/formulario.html', {'form': form})

def editar_paciente(request, pk):
    paciente = Paciente.objects.get(id=pk)
    form = PacienteForm(request.POST or None, instance=paciente)
    if form.is_valid():
        form.save()
        return redirect('lista_pacientes')
    return render(request, 'clinica/formulario.html', {'form': form})

def eliminar_paciente(request, pk):
    paciente = Paciente.objects.get(id=pk)
    if request.method == 'POST':
        paciente.delete()
        return redirect('lista_pacientes')
    return render(request, 'clinica/eliminar_confirmar.html', {'paciente': paciente})

# -------------------- DOCTOR --------------------
def lista_doctores(request):
    doctores = Doctor.objects.all()
    return render(request, 'clinica/lista_doctores.html', {'doctores': doctores})

def crear_doctor(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_doctores')
    return render(request, 'clinica/formulario.html', {'form': form})

def editar_doctor(request, id):
    doctor = Doctor.objects.get(id=id)
    form = DoctorForm(request.POST or None, instance=doctor)
    if form.is_valid():
        form.save()
        return redirect('lista_doctores')
    return render(request, 'clinica/formulario.html', {'form': form})

def eliminar_doctor(request, id):
    doctor = Doctor.objects.get(id=id)
    if request.method == 'POST':
        doctor.delete()
        return redirect('lista_doctores')
    return render(request, 'clinica/eliminar_confirmar.html', {'objeto': doctor})

# -------------------- ESPECIALIDAD --------------------
def lista_especialidades(request):
    especialidades = Especialidad.objects.all()
    return render(request, 'clinica/lista_especialidades.html', {'especialidades': especialidades})

def crear_especialidad(request):
    form = EspecialidadForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_especialidades')
    return render(request, 'clinica/formulario.html', {'form': form})

def editar_especialidad(request, id):
    especialidad = Especialidad.objects.get(id=id)
    form = EspecialidadForm(request.POST or None, instance=especialidad)
    if form.is_valid():
        form.save()
        return redirect('lista_especialidades')
    return render(request, 'clinica/formulario.html', {'form': form})

def eliminar_especialidad(request, id):
    especialidad = Especialidad.objects.get(id=id)
    if request.method == 'POST':
        especialidad.delete()
        return redirect('lista_especialidades')
    return render(request, 'clinica/eliminar_confirmar.html', {'objeto': especialidad})

# -------------------- CITA --------------------
def lista_citas(request):
    citas = Cita.objects.all()
    return render(request, 'clinica/lista_citas.html', {'citas': citas})

def crear_cita(request):
    form = CitaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_citas')
    return render(request, 'clinica/formulario.html', {'form': form})

def editar_cita(request, id):
    cita = Cita.objects.get(id=id)
    form = CitaForm(request.POST or None, instance=cita)
    if form.is_valid():
        form.save()
        return redirect('lista_citas')
    return render(request, 'clinica/formulario.html', {'form': form})

def eliminar_cita(request, id):
    cita = Cita.objects.get(id=id)
    if request.method == 'POST':
        cita.delete()
        return redirect('lista_citas')
    return render(request, 'clinica/eliminar_confirmar.html', {'objeto': cita})

# -------------------- EXPORTAR VIEWS --------------------
def exportar_pacientes_view(request):
    try:
        exportar_pacientes()
        archivo_json = os.path.join(settings.BASE_DIR, 'pacientes.json')

        if os.path.exists(archivo_json):
            with open(archivo_json, 'r', encoding='utf-8') as file:
                contenido = file.read()

            response = HttpResponse(contenido, content_type='application/json')
            response['Content-Disposition'] = 'attachment; filename="pacientes.json"'
            return response
        else:
            return JsonResponse({'error': 'No se pudo generar el archivo de exportación'})
    except Exception as e:
        return JsonResponse({'error': f'Error al exportar: {str(e)}'})

def exportar_doctores_view(request):
    try:
        exportar_doctores()
        archivo_json = os.path.join(settings.BASE_DIR, 'doctores.json')

        if os.path.exists(archivo_json):
            with open(archivo_json, 'r', encoding='utf-8') as file:
                contenido = file.read()

            response = HttpResponse(contenido, content_type='application/json')
            response['Content-Disposition'] = 'attachment; filename="doctores.json"'
            return response
        else:
            return JsonResponse({'error': 'No se pudo generar el archivo de exportación'})
    except Exception as e:
        return JsonResponse({'error': f'Error al exportar: {str(e)}'})

def exportar_especialidades_view(request):
    try:
        exportar_especialidades()
        archivo_json = os.path.join(settings.BASE_DIR, 'especialidades.json')

        if os.path.exists(archivo_json):
            with open(archivo_json, 'r', encoding='utf-8') as file:
                contenido = file.read()

            response = HttpResponse(contenido, content_type='application/json')
            response['Content-Disposition'] = 'attachment; filename="especialidades.json"'
            return response
        else:
            return JsonResponse({'error': 'No se pudo generar el archivo de exportación'})
    except Exception as e:
        return JsonResponse({'error': f'Error al exportar: {str(e)}'})

def exportar_citas_view(request):
    try:
        exportar_citas()
        archivo_json = os.path.join(settings.BASE_DIR, 'citas.json')

        if os.path.exists(archivo_json):
            with open(archivo_json, 'r', encoding='utf-8') as file:
                contenido = file.read()

            response = HttpResponse(contenido, content_type='application/json')
            response['Content-Disposition'] = 'attachment; filename="citas.json"'
            return response
        else:
            return JsonResponse({'error': 'No se pudo generar el archivo de exportación'})
    except Exception as e:
        return JsonResponse({'error': f'Error al exportar: {str(e)}'})

# -------------------- IMPORTAR VIEWS --------------------
def importar_pacientes_view(request):
    if request.method == 'POST':
        if 'file' not in request.FILES:
            messages.error(request, 'No se seleccionó ningún archivo')
            return render(request, 'clinica/importar_pacientes.html')

        file = request.FILES['file']

        if not file.name:
            messages.error(request, 'El archivo seleccionado está vacío')
            return render(request, 'clinica/importar_pacientes.html')

        try:
            importar_pacientes(file)
            messages.success(request, 'Pacientes importados correctamente!')
            return redirect('lista_pacientes')
        except Exception as e:
            messages.error(request, f'Error al importar pacientes: {str(e)}')
            return render(request, 'clinica/importar_pacientes.html')

    return render(request, 'clinica/importar_pacientes.html')

def importar_doctores_view(request):
    if request.method == 'POST':
        if 'file' not in request.FILES:
            messages.error(request, 'No se seleccionó ningún archivo')
            return render(request, 'clinica/importar_doctores.html')

        file = request.FILES['file']

        if not file.name:
            messages.error(request, 'El archivo seleccionado está vacío')
            return render(request, 'clinica/importar_doctores.html')

        try:
            importar_doctores(file)
            messages.success(request, 'Doctores importados correctamente!')
            return redirect('lista_doctores')
        except Exception as e:
            messages.error(request, f'Error al importar doctores: {str(e)}')
            return render(request, 'clinica/importar_doctores.html')

    return render(request, 'clinica/importar_doctores.html')

def importar_especialidades_view(request):
    if request.method == 'POST':
        if 'file' not in request.FILES:
            messages.error(request, 'No se seleccionó ningún archivo')
            return render(request, 'clinica/importar_especialidades.html')

        file = request.FILES['file']

        if not file.name:
            messages.error(request, 'El archivo seleccionado está vacío')
            return render(request, 'clinica/importar_especialidades.html')

        try:
            importar_especialidades(file)
            messages.success(request, 'Especialidades importadas correctamente!')
            return redirect('lista_especialidades')
        except Exception as e:
            messages.error(request, f'Error al importar especialidades: {str(e)}')
            return render(request, 'clinica/importar_especialidades.html')

    return render(request, 'clinica/importar_especialidades.html')

def importar_citas_view(request):
    if request.method == 'POST':
        if 'file' not in request.FILES:
            messages.error(request, 'No se seleccionó ningún archivo')
            return render(request, 'clinica/importar_citas.html')

        file = request.FILES['file']

        if not file.name:
            messages.error(request, 'El archivo seleccionado está vacío')
            return render(request, 'clinica/importar_citas.html')

        try:
            importar_citas(file)
            messages.success(request, 'Citas importadas correctamente!')
            return redirect('lista_citas')
        except Exception as e:
            messages.error(request, f'Error al importar citas: {str(e)}')
            return render(request, 'clinica/importar_citas.html')

    return render(request, 'clinica/importar_citas.html')
