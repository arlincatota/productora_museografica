from django import forms
from .models import Disenador, Museo, Modulo

class DisenadorForm(forms.ModelForm):
    class Meta:
        model = Disenador
        fields = ["nombres", "apellidos", "correo", "telefono"]

        labels = {
            "nombres": "Nombres",
            "apellidos": "Apellidos",
            "correo": "Correo electrónico",
            "telefono": "Teléfono",
        }

        widgets = {
            "nombres": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "apellidos": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "correo": forms.EmailInput(
                attrs={"class": "form-control"}
            ),
            "telefono": forms.TextInput(
                attrs={"class": "form-control"}
            ),
        }

class MuseoForm(forms.ModelForm):
    class Meta:
        model = Museo
        fields = [
            "nombre",
            "ciudad",
            "direccion",
            "correo",
            "telefono",
        ]

        labels = {
            "nombre": "Nombre del museo",
            "ciudad": "Ciudad",
            "direccion": "Dirección",
            "correo": "Correo electrónico",
            "telefono": "Teléfono",
        }

        widgets = {
            "nombre": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "ciudad": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "direccion": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "correo": forms.EmailInput(
                attrs={"class": "form-control"}
            ),
            "telefono": forms.TextInput(
                attrs={"class": "form-control"}
            ),
        }

class ModuloForm(forms.ModelForm):
    class Meta:
        model = Modulo

        fields = [
            "nombre",
            "descripcion",
            "disenador",
            "museo",
            "fecha_entrega",
            "estado",
        ]

        labels = {
            "nombre": "Nombre del módulo",
            "descripcion": "Descripción",
            "disenador": "Diseñador responsable",
            "museo": "Museo destinatario",
            "fecha_entrega": "Fecha de entrega",
            "estado": "Estado",
        }

        widgets = {
            "nombre": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "descripcion": forms.Textarea(
                attrs={"class": "form-control", "rows": 3}
            ),
            "disenador": forms.Select(
                attrs={"class": "form-select"}
            ),
            "museo": forms.Select(
                attrs={"class": "form-select"}
            ),
            "fecha_entrega": forms.DateInput(
                format="%Y-%m-%d",
                attrs={
                    "class": "form-control",
                    "type": "date",
                },
            ),
            "estado": forms.Select(
                attrs={"class": "form-select"}
            ),
        }