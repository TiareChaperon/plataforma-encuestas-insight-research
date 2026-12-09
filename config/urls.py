from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView


urlpatterns = [

    path(
        "",
        RedirectView.as_view(
            url="/login/",
            permanent=False
        )
    ),

    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "",
        include("usuarios.urls")
    ),

    path(
        "encuestas/",
        include("encuestas.urls")
    ),

    path(
    "respuestas/",
    include("respuestas.urls")
    ),
]
