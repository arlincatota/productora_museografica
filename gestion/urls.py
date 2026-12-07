from django.urls import path
from . import views

app_name = "gestion"

urlpatterns = [
    path("", views.inicio, name="inicio"),

    path(
        "disenadores/",
        views.listar_disenadores,
        name="listar_disenadores",
    ),
    path(
        "disenadores/nuevo/",
        views.nuevo_disenador,
        name="nuevo_disenador",
    ),
    path(
        "disenadores/<int:pk>/editar/",
        views.editar_disenador,
        name="editar_disenador",
    ),
    path(
        "disenadores/<int:pk>/eliminar/",
        views.eliminar_disenador,
        name="eliminar_disenador",
    ),
        path(
        "museos/",
        views.listar_museos,
        name="listar_museos",
    ),
    path(
        "museos/nuevo/",
        views.nuevo_museo,
        name="nuevo_museo",
    ),
    path(
        "museos/<int:pk>/editar/",
        views.editar_museo,
        name="editar_museo",
    ),
    path(
        "museos/<int:pk>/eliminar/",
        views.eliminar_museo,
        name="eliminar_museo",
    ),
        path(
        "modulos/",
        views.listar_modulos,
        name="listar_modulos",
    ),
    path(
        "modulos/nuevo/",
        views.nuevo_modulo,
        name="nuevo_modulo",
    ),
    path(
        "modulos/<int:pk>/editar/",
        views.editar_modulo,
        name="editar_modulo",
    ),
    path(
        "modulos/<int:pk>/eliminar/",
        views.eliminar_modulo,
        name="eliminar_modulo",
    ),
]

