from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):

    class Rol(models.TextChoices):
        ADMINISTRADOR = "ADMIN", "Administrador"
        ANALISTA = "ANALISTA", "Analista"
        CLIENTE = "CLIENTE", "Cliente"
        ENCUESTADO = "ENCUESTADO", "Encuestado"

    rol = models.CharField(
        max_length=20,
        choices=Rol.choices,
        default=Rol.ENCUESTADO,
    )

    def __str__(self):
        return f"{self.username} - {self.get_rol_display()}"
