from django.conf import settings
from django.db import models


class Encuesta(models.Model):

    class Modalidad(models.TextChoices):
        ANONIMA = "ANONIMA", "Anónima"
        IDENTIFICADA = "IDENTIFICADA", "Identificada"

    titulo = models.CharField(
        max_length=200
    )

    descripcion = models.TextField(
        blank=True
    )

    modalidad = models.CharField(
        max_length=20,
        choices=Modalidad.choices
    )

    fecha_inicio = models.DateField()

    fecha_termino = models.DateField()

    creada_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="encuestas_creadas"
    )

    creada_en = models.DateTimeField(
        auto_now_add=True
    )

    activa = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.titulo
