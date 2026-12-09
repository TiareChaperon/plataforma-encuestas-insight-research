from django.contrib import admin

from .models import Encuesta


@admin.register(Encuesta)
class EncuestaAdmin(admin.ModelAdmin):

    list_display = (
        "titulo",
        "modalidad",
        "fecha_inicio",
        "fecha_termino",
        "creada_por",
        "activa",
    )

    list_filter = (
        "modalidad",
        "activa",
    )

    search_fields = (
        "titulo",
    )
