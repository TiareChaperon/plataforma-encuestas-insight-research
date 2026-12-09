from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from usuarios.models import Usuario
from usuarios.views import rol_requerido

from .forms import (
    EncuestaForm,
    GrupoParticipantesForm,
    OpcionForm,
    PreguntaForm,
)

from .models import (
    Encuesta,
    GrupoParticipantes,
    Pregunta,
)


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def crear_encuesta(request):

    if request.method == "POST":
        form = EncuestaForm(
            request.POST
        )

        if form.is_valid():

            encuesta = form.save(
                commit=False
            )

            encuesta.creada_por = (
                request.user
            )

            encuesta.save()

            form.save_m2m()

            return redirect(
                "detalle_encuesta",
                encuesta.id
            )

    else:
        form = EncuestaForm()

    return render(
        request,
        "encuestas/crear_encuesta.html",
        {
            "form": form
        }
    )


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def lista_encuestas(request):

    encuestas = (
        Encuesta.objects
        .all()
        .order_by("-creada_en")
    )

    return render(
        request,
        "encuestas/lista_encuestas.html",
        {
            "encuestas": encuestas
        }
    )


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def detalle_encuesta(
    request,
    encuesta_id
):

    encuesta = get_object_or_404(
        Encuesta,
        id=encuesta_id
    )

    return render(
        request,
        "encuestas/detalle_encuesta.html",
        {
            "encuesta": encuesta
        }
    )


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def editar_encuesta(
    request,
    encuesta_id
):

    encuesta = get_object_or_404(
        Encuesta,
        id=encuesta_id
    )

    if request.method == "POST":

        form = EncuestaForm(
            request.POST,
            instance=encuesta
        )

        if form.is_valid():

            form.save()

            return redirect(
                "detalle_encuesta",
                encuesta.id
            )

    else:

        form = EncuestaForm(
            instance=encuesta
        )

    return render(
        request,
        "encuestas/editar_encuesta.html",
        {
            "form": form,
            "encuesta": encuesta,
        }
    )


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def agregar_pregunta(
    request,
    encuesta_id
):

    encuesta = get_object_or_404(
        Encuesta,
        id=encuesta_id
    )

    if request.method == "POST":

        form = PreguntaForm(
            request.POST
        )

        if form.is_valid():

            pregunta = form.save(
                commit=False
            )

            pregunta.encuesta = encuesta

            pregunta.save()

            return redirect(
                "detalle_encuesta",
                encuesta.id
            )

    else:
        form = PreguntaForm()

    return render(
        request,
        "encuestas/agregar_pregunta.html",
        {
            "form": form,
            "encuesta": encuesta,
        }
    )


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def agregar_opcion(
    request,
    pregunta_id
):

    pregunta = get_object_or_404(
        Pregunta,
        id=pregunta_id
    )

    tipos_con_opciones = [
        Pregunta.Tipo.OPCION_MULTIPLE,
        Pregunta.Tipo.SELECCION_UNICA,
    ]

    if pregunta.tipo not in tipos_con_opciones:

        return redirect(
            "detalle_encuesta",
            pregunta.encuesta.id
        )

    if request.method == "POST":

        form = OpcionForm(
            request.POST
        )

        if form.is_valid():

            opcion = form.save(
                commit=False
            )

            opcion.pregunta = pregunta

            opcion.save()

            return redirect(
                "detalle_encuesta",
                pregunta.encuesta.id
            )

    else:
        form = OpcionForm()

    return render(
        request,
        "encuestas/agregar_opcion.html",
        {
            "form": form,
            "pregunta": pregunta,
        }
    )


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def crear_grupo(request):

    if request.method == "POST":

        form = GrupoParticipantesForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                "lista_grupos"
            )

    else:

        form = GrupoParticipantesForm()

    return render(
        request,
        "encuestas/crear_grupo.html",
        {
            "form": form
        }
    )


@rol_requerido(
    Usuario.Rol.ADMINISTRADOR
)
def lista_grupos(request):

    grupos = (
        GrupoParticipantes.objects
        .all()
        .order_by("nombre")
    )

    return render(
        request,
        "encuestas/lista_grupos.html",
        {
            "grupos": grupos
        }
    )
