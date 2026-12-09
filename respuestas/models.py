from django.conf import settings
from django.db import models

from encuestas.models import Encuesta, Opcion, Pregunta


class Participacion(models.Model):

    encuesta = models.ForeignKey(
        Encuesta,
        on_delete=models.CASCADE,
        related_name="participaciones"
    )

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="participaciones"
    )

    fecha_envio = models.DateTimeField(
        auto_now_add=True
    )

    completada = models.BooleanField(
        default=True
    )

    def __str__(self):
        return f"Participación {self.id} - {self.encuesta.titulo}"


class Respuesta(models.Model):

    participacion = models.ForeignKey(
        Participacion,
        on_delete=models.CASCADE,
        related_name="respuestas"
    )

    pregunta = models.ForeignKey(
        Pregunta,
        on_delete=models.PROTECT,
        related_name="respuestas"
    )

    texto = models.TextField(
        blank=True
    )

    opciones = models.ManyToManyField(
        Opcion,
        blank=True,
        related_name="respuestas"
    )

    def __str__(self):
        return f"Respuesta a: {self.pregunta.enunciado}"

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "participacion",
                    "pregunta"
                ],
                name="respuesta_unica_por_pregunta"
            )
        ]
