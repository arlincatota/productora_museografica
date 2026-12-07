from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.views.decorators.http import require_POST
from .forms import DisenadorForm, MuseoForm, ModuloForm
from .models import Disenador, Museo, Modulo



def inicio(request):
    datos = {
        "total_disenadores": Disenador.objects.count(),
        "total_museos": Museo.objects.count(),
        "total_modulos": Modulo.objects.count(),
    }

    return render(request, "gestion/inicio.html", datos)

def listar_disenadores(request):
    disenadores = Disenador.objects.all()

    return render(
        request,
        "gestion/disenadores/listar.html",
        {"disenadores": disenadores},
    )


def nuevo_disenador(request):
    if request.method == "POST":
        formulario = DisenadorForm(request.POST)

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "Diseñador registrado correctamente.",
            )

            return redirect("gestion:listar_disenadores")
    else:
        formulario = DisenadorForm()

    return render(
        request,
        "gestion/disenadores/nuevo.html",
        {"formulario": formulario},
    )

def editar_disenador(request, pk):
    disenador = get_object_or_404(Disenador, pk=pk)

    if request.method == "POST":
        formulario = DisenadorForm(
            request.POST,
            instance=disenador,
        )

        if formulario.is_valid():
            formulario.save()
            messages.success(
                request,
                "Diseñador actualizado correctamente.",
            )
            return redirect("gestion:listar_disenadores")
    else:
        formulario = DisenadorForm(instance=disenador)

    return render(
        request,
        "gestion/disenadores/editar.html",
        {"formulario": formulario},
    )


@require_POST
def eliminar_disenador(request, pk):
    disenador = get_object_or_404(Disenador, pk=pk)

    try:
        disenador.delete()
        messages.success(
            request,
            "Diseñador eliminado correctamente.",
        )
    except ProtectedError:
        messages.error(
            request,
            "No puedes eliminar este diseñador porque tiene módulos asignados.",
        )

    return redirect("gestion:listar_disenadores")

def listar_museos(request):
    museos = Museo.objects.all()

    return render(
        request,
        "gestion/museos/listar.html",
        {"museos": museos},
    )


def nuevo_museo(request):
    if request.method == "POST":
        formulario = MuseoForm(request.POST)

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "Museo registrado correctamente.",
            )

            return redirect("gestion:listar_museos")
    else:
        formulario = MuseoForm()

    return render(
        request,
        "gestion/museos/nuevo.html",
        {"formulario": formulario},
    )


def editar_museo(request, pk):
    museo = get_object_or_404(Museo, pk=pk)

    if request.method == "POST":
        formulario = MuseoForm(
            request.POST,
            instance=museo,
        )

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "Museo actualizado correctamente.",
            )

            return redirect("gestion:listar_museos")
    else:
        formulario = MuseoForm(instance=museo)

    return render(
        request,
        "gestion/museos/editar.html",
        {"formulario": formulario},
    )


@require_POST
def eliminar_museo(request, pk):
    museo = get_object_or_404(Museo, pk=pk)

    try:
        museo.delete()

        messages.success(
            request,
            "Museo eliminado correctamente.",
        )
    except ProtectedError:
        messages.error(
            request,
            "No puedes eliminar este museo porque tiene módulos asignados.",
        )

    return redirect("gestion:listar_museos")

def listar_modulos(request):
    modulos = Modulo.objects.select_related(
        "disenador",
        "museo",
    ).all()

    return render(
        request,
        "gestion/modulos/listar.html",
        {"modulos": modulos},
    )


def nuevo_modulo(request):
    if request.method == "POST":
        formulario = ModuloForm(request.POST)

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "Módulo registrado correctamente.",
            )

            return redirect("gestion:listar_modulos")
    else:
        formulario = ModuloForm()

    return render(
        request,
        "gestion/modulos/nuevo.html",
        {"formulario": formulario},
    )


def editar_modulo(request, pk):
    modulo = get_object_or_404(Modulo, pk=pk)

    if request.method == "POST":
        formulario = ModuloForm(
            request.POST,
            instance=modulo,
        )

        if formulario.is_valid():
            formulario.save()

            messages.success(
                request,
                "Módulo actualizado correctamente.",
            )

            return redirect("gestion:listar_modulos")
    else:
        formulario = ModuloForm(instance=modulo)

    return render(
        request,
        "gestion/modulos/editar.html",
        {"formulario": formulario},
    )


@require_POST
def eliminar_modulo(request, pk):
    modulo = get_object_or_404(Modulo, pk=pk)
    modulo.delete()

    messages.success(
        request,
        "Módulo eliminado correctamente.",
    )

    return redirect("gestion:listar_modulos")