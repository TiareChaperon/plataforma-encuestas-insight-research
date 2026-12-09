from django.urls import path

from . import views


urlpatterns = [

    path(
        "",
        views.encuestas_disponibles,
        name="encuestas_disponibles"
    ),

    path(
        "<int:encuesta_id>/responder/",
        views.responder_encuesta,
        name="responder_encuesta"
    ),

    path(
        "enviada/",
        views.respuesta_enviada,
        name="respuesta_enviada"
    ),
]
