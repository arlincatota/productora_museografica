from django.contrib import admin
from .models import Disenador, Museo, Modulo


@admin.register(Disenador)
class DisenadorAdmin(admin.ModelAdmin):
    list_display = ("nombres", "apellidos", "correo", "telefono")
    search_fields = ("nombres", "apellidos", "correo")


@admin.register(Museo)
class MuseoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "ciudad", "correo", "telefono")
    search_fields = ("nombre", "ciudad")


@admin.register(Modulo)
class ModuloAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "disenador",
        "museo",
        "fecha_entrega",
        "estado",
    )
    list_filter = ("estado", "museo", "disenador")
    search_fields = ("nombre", "descripcion")