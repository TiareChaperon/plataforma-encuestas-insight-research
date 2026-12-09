from django.conf import settings
from django.db import models


class GrupoParticipantes(models.Model):
    nombre = models.CharField(
        max_length=150,
        unique=True
    )

    descripcion = models.TextField(
        blank=True
    )

    participantes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name="grupos_participacion"
    )

    def __str__(self):
        return self.nombre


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

    grupos_permitidos = models.ManyToManyField(
        GrupoParticipantes,
        blank=True,
        related_name="encuestas"
    )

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


class Pregunta(models.Model):

    class Tipo(models.TextChoices):
        TEXTO_ABIERTO = (
            "TEXTO_ABIERTO",
            "Texto abierto"
        )

        OPCION_MULTIPLE = (
            "OPCION_MULTIPLE",
            "Opción múltiple"
        )

        SELECCION_UNICA = (
            "SELECCION_UNICA",
            "Selección única"
        )

        ESCALA_LIKERT = (
            "ESCALA_LIKERT",
            "Escala Likert"
        )

    encuesta = models.ForeignKey(
        Encuesta,
        on_delete=models.CASCADE,
        related_name="preguntas"
    )

    enunciado = models.CharField(
        max_length=500
    )

    tipo = models.CharField(
        max_length=30,
        choices=Tipo.choices
    )

    obligatoria = models.BooleanField(
        default=True
    )

    orden = models.PositiveIntegerField(
        default=1
    )

    def __str__(self):
        return self.enunciado


class Opcion(models.Model):
    pregunta = models.ForeignKey(
        Pregunta,
        on_delete=models.CASCADE,
        related_name="opciones"
    )

    texto = models.CharField(
        max_length=250
    )

    def __str__(self):
        return self.texto
