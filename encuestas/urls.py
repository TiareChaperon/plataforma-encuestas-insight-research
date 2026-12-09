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

    path(
        "<int:encuesta_id>/",
        views.detalle_encuesta,
        name="detalle_encuesta"
    ),

    path(
        "<int:encuesta_id>/editar/",
        views.editar_encuesta,
        name="editar_encuesta"
    ),

    path(
        "<int:encuesta_id>/preguntas/crear/",
        views.agregar_pregunta,
        name="agregar_pregunta"
    ),

    path(
        "preguntas/<int:pregunta_id>/opciones/crear/",
        views.agregar_opcion,
        name="agregar_opcion"
    ),

    path(
        "grupos/",
        views.lista_grupos,
        name="lista_grupos"
    ),

    path(
        "grupos/crear/",
        views.crear_grupo,
        name="crear_grupo"
    ),
]
