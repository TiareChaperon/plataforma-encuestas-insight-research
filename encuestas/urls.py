from django.urls import path

from . import views


urlpatterns = [

    path(
        "",
        views.lista_encuestas,
        name="lista_encuestas"
    ),

    path(
        "crear/",
        views.crear_encuesta,
        name="crear_encuesta"
    ),
]
