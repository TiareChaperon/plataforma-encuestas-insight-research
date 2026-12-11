from django.contrib import admin

from .models import Reporte


@admin.register(Reporte)
class ReporteAdmin(admin.ModelAdmin):
    list_display = (
        "titulo",
        "encuesta",
        "creado_por",
        "estado",
        "actualizado_en",
    )
    list_filter = ("estado",)
    search_fields = ("titulo", "encuesta__titulo")