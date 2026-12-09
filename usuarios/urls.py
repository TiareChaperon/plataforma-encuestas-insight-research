from django.contrib.auth.views import LogoutView
from django.urls import path

from . import views


urlpatterns = [
    path(
        "login/",
        views.InicioSesionView.as_view(),
        name="login"
    ),

    path(
        "logout/",
        LogoutView.as_view(),
        name="logout"
    ),

    path(
        "inicio/",
        views.inicio,
        name="inicio"
    ),

    path(
        "administrador/",
        views.panel_admin,
        name="panel_admin"
    ),

    path(
        "analista/",
        views.panel_analista,
        name="panel_analista"
    ),

    path(
        "cliente/",
        views.panel_cliente,
        name="panel_cliente"
    ),

    path(
        "encuestado/",
        views.panel_encuestado,
        name="panel_encuestado"
    ),
]
