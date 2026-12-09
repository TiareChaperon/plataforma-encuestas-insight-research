from django.shortcuts import redirect, render

from usuarios.models import Usuario
from usuarios.views import rol_requerido

from .forms import EncuestaForm
from .models import Encuesta


@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def crear_encuesta(request):

    if request.method == "POST":

        form = EncuestaForm(request.POST)

        if form.is_valid():

            encuesta = form.save(commit=False)

            encuesta.creada_por = request.user

            encuesta.save()

            return redirect("lista_encuestas")

    else:
        form = EncuestaForm()

    return render(
        request,
        "encuestas/crear_encuesta.html",
        {
            "form": form
        }
    )


@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def lista_encuestas(request):

    encuestas = Encuesta.objects.all().order_by(
        "-creada_en"
    )

    return render(
        request,
        "encuestas/lista_encuestas.html",
        {
            "encuestas": encuestas
        }
    )
