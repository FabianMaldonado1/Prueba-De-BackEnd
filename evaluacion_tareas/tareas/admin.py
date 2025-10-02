from django.contrib import admin
from .models import Tarea   


@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "descripcion", "prioridad", "vigente", "fecha_creacion","fecha_limite")
    list_filter = ("prioridad", "fecha_limite", "vigente")
    search_field = ("titulo", "descripcion", "vigente")

