from django.contrib import admin
from .models import Paciente, Doctor, Especialidad, Cita

admin.site.register(Paciente)
admin.site.register(Doctor)
admin.site.register(Especialidad)
admin.site.register(Cita)
