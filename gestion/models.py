from django.db import models


class Disenador(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True)

    class Meta:
        verbose_name = "Diseñador"
        verbose_name_plural = "Diseñadores"
        ordering = ["apellidos", "nombres"]

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


class Museo(models.Model):
    nombre = models.CharField(max_length=150)
    ciudad = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20, blank=True)

    class Meta:
        verbose_name = "Museo"
        verbose_name_plural = "Museos"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Modulo(models.Model):
    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("en_desarrollo", "En desarrollo"),
        ("entregado", "Entregado"),
    ]

    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    fecha_entrega = models.DateField()
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default="pendiente",
    )

    disenador = models.ForeignKey(
        Disenador,
        on_delete=models.PROTECT,
        related_name="modulos",
        verbose_name="Diseñador",
    )

    museo = models.ForeignKey(
        Museo,
        on_delete=models.PROTECT,
        related_name="modulos",
    )

    class Meta:
        verbose_name = "Módulo interactivo"
        verbose_name_plural = "Módulos interactivos"
        ordering = ["-id"]

    def __str__(self):
        return self.nombre