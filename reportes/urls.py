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

    # RF-07: Revisión y aprobación de reportes (Cliente)
    path(
        "revision/",
        views.revisar_reportes,
        name="revisar_reportes",
    ),
    path(
        "revision/<int:reporte_id>/",
        views.detalle_revision_reporte,
        name="detalle_revision_reporte",
    ),

    # RF-08: Consulta de informes aprobados (Cliente)
    path(
        "aprobados/",
        views.informes_aprobados,
        name="informes_aprobados",
    ),
    path(
        "aprobados/<int:reporte_id>/",
        views.detalle_informe_aprobado,
        name="detalle_informe_aprobado",
    ),
]