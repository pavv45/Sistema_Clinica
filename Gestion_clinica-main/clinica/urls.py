from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # Rutas para pacientes
    path('pacientes/', views.lista_pacientes, name='lista_pacientes'),
    path('pacientes/nuevo/', views.crear_paciente, name='crear_paciente'),

    # Rutas para doctores
    path('doctores/', views.lista_doctores, name='lista_doctores'),
    path('doctores/nuevo/', views.crear_doctor, name='crear_doctor'),

    # Rutas para especialidades
    path('especialidades/', views.lista_especialidades, name='lista_especialidades'),
    path('especialidades/nueva/', views.crear_especialidad, name='crear_especialidad'),

    # Rutas para citas
    path('citas/', views.lista_citas, name='lista_citas'),
    path('citas/nueva/', views.crear_cita, name='crear_cita'),

    # Rutas para editar y eliminar
    path('pacientes/editar/<int:pk>/', views.editar_paciente, name='editar_paciente'),
    path('pacientes/eliminar/<int:pk>/', views.eliminar_paciente, name='eliminar_paciente'),

    path('doctores/editar/<int:id>/', views.editar_doctor, name='editar_doctor'),
    path('doctores/eliminar/<int:id>/', views.eliminar_doctor, name='eliminar_doctor'),

    path('especialidades/editar/<int:id>/', views.editar_especialidad, name='editar_especialidad'),
    path('especialidades/eliminar/<int:id>/', views.eliminar_especialidad, name='eliminar_especialidad'),

    path('citas/editar/<int:id>/', views.editar_cita, name='editar_cita'),
    path('citas/eliminar/<int:id>/', views.eliminar_cita, name='eliminar_cita'),
    # Rutas para exportación de JSON
    path('exportar/pacientes/', views.exportar_pacientes_view, name='exportar_pacientes'),
    path('exportar/doctores/', views.exportar_doctores_view, name='exportar_doctores'),
    path('exportar/especialidades/', views.exportar_especialidades_view, name='exportar_especialidades'),
    path('exportar/citas/', views.exportar_citas_view, name='exportar_citas'),

    # Rutas para importación de JSON
    path('importar/pacientes/', views.importar_pacientes_view, name='importar_pacientes'),
    path('importar/doctores/', views.importar_doctores_view, name='importar_doctores'),
    path('importar/especialidades/', views.importar_especialidades_view, name='importar_especialidades'),
    path('importar/citas/', views.importar_citas_view, name='importar_citas'),
]
