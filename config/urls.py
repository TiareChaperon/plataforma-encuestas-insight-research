from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView


urlpatterns = [

    # Página inicial
    path(
        "",
        RedirectView.as_view(
            pattern_name="login",
            permanent=False,
        ),
    ),

    # Administración Django
    path(
        "admin/",
        admin.site.urls,
    ),

    # Usuarios
    path(
        "",
        include(
            "usuarios.urls"
        ),
    ),

    # Encuestas
    path(
        "encuestas/",
        include(
            "encuestas.urls"
        ),
    ),

    # Respuestas
    path(
        "respuestas/",
        include(
            "respuestas.urls"
        ),
    ),
    # Reportes y Análisis
    path(
        "reportes/",
        include(
            "reportes.urls"
        ),
    ),
]
# ======================================================
# MANEJO DE ERRORES
# ======================================================

handler403 = "usuarios.views.error_403"
