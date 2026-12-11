from django.contrib import admin

from .models import Encuesta
from .models import Encuesta, Pregunta, Opcion

admin.site.register(Pregunta)
admin.site.register(Opcion)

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
