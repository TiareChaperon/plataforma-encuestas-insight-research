from django.urls import path

from . import views


urlpatterns = [
    # RF-05: Análisis de resultados (Analista)
    path(
        "analisis/",
        views.lista_encuestas_analisis,
        name="lista_encuestas_analisis",
    ),
    path(
        "analisis/<int:encuesta_id>/",
        views.analizar_resultados,
        name="analizar_resultados",
    ),

    # RF-06: Gestión de reportes ejecutivos (Analista)
    path(
        "gestion/",
        views.gestionar_reportes,
        name="gestionar_reportes",
    ),
    path(
        "gestion/crear/",
        views.crear_reporte,
        name="crear_reporte",
    ),
    path(
        "gestion/<int:reporte_id>/editar/",
        views.editar_reporte,
        name="editar_reporte",
    ),
]