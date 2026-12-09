from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.db.models import Q
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)
from django.utils import timezone

from encuestas.models import (
    Encuesta,
    Opcion,
    Pregunta,
)
from usuarios.models import Usuario
from usuarios.views import rol_requerido

from .models import (
    Participacion,
    Respuesta,
)


def encuesta_disponible_para_usuario(
    encuesta,
    usuario
):

    hoy = timezone.localdate()

    if not encuesta.activa:
        return False

    if hoy < encuesta.fecha_inicio:
        return False

    if hoy > encuesta.fecha_termino:
        return False

    grupos = encuesta.grupos_permitidos.all()

    if grupos.exists():

        if not grupos.filter(
            participantes=usuario
        ).exists():

            return False

    return True


@rol_requerido(
    Usuario.Rol.ENCUESTADO
)
def encuestas_disponibles(request):

    hoy = timezone.localdate()

    encuestas = (
        Encuesta.objects
        .filter(
            activa=True,
            fecha_inicio__lte=hoy,
            fecha_termino__gte=hoy,
        )
        .filter(
            Q(grupos_permitidos__isnull=True)
            |
            Q(
                grupos_permitidos__participantes=
                request.user
            )
        )
        .distinct()
        .order_by("fecha_termino")
    )

    respondidas = set(
        Participacion.objects.filter(
            usuario=request.user,
            completada=True,
            encuesta__modalidad=
            Encuesta.Modalidad.IDENTIFICADA
        ).values_list(
            "encuesta_id",
            flat=True
        )
    )

    return render(
        request,
        "respuestas/encuestas_disponibles.html",
        {
            "encuestas": encuestas,
            "respondidas": respondidas,
        }
    )


@rol_requerido(
    Usuario.Rol.ENCUESTADO
)
def responder_encuesta(
    request,
    encuesta_id
):

    encuesta = get_object_or_404(
        Encuesta,
        id=encuesta_id
    )

    if not encuesta_disponible_para_usuario(
        encuesta,
        request.user
    ):
        raise PermissionDenied

    if (
        encuesta.modalidad
        == Encuesta.Modalidad.IDENTIFICADA
        and Participacion.objects.filter(
            encuesta=encuesta,
            usuario=request.user,
            completada=True
        ).exists()
    ):
        raise PermissionDenied(
            "Esta encuesta ya fue respondida."
        )

    preguntas = (
        encuesta.preguntas
        .prefetch_related("opciones")
        .order_by("orden", "id")
    )

    errores = {}

    if request.method == "POST":

        datos_respuestas = {}

        for pregunta in preguntas:

            clave = f"pregunta_{pregunta.id}"

            if (
                pregunta.tipo
                == Pregunta.Tipo.OPCION_MULTIPLE
            ):

                valores = request.POST.getlist(
                    clave
                )

                if (
                    pregunta.obligatoria
                    and not valores
                ):
                    errores[pregunta.id] = (
                        "Esta pregunta es obligatoria."
                    )

                opciones = Opcion.objects.filter(
                    pregunta=pregunta,
                    id__in=valores
                )

                datos_respuestas[pregunta.id] = {
                    "tipo": "opciones",
                    "valor": list(opciones),
                }

            elif (
                pregunta.tipo
                == Pregunta.Tipo.SELECCION_UNICA
            ):

                valor = request.POST.get(
                    clave,
                    ""
                )

                if (
                    pregunta.obligatoria
                    and not valor
                ):
                    errores[pregunta.id] = (
                        "Esta pregunta es obligatoria."
                    )

                opcion = None

                if valor:
                    opcion = Opcion.objects.filter(
                        pregunta=pregunta,
                        id=valor
                    ).first()

                datos_respuestas[pregunta.id] = {
                    "tipo": "opcion",
                    "valor": opcion,
                }

            elif (
                pregunta.tipo
                == Pregunta.Tipo.ESCALA_LIKERT
            ):

                valor = request.POST.get(
                    clave,
                    ""
                ).strip()

                if (
                    pregunta.obligatoria
                    and not valor
                ):
                    errores[pregunta.id] = (
                        "Esta pregunta es obligatoria."
                    )

                if valor and valor not in [
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                ]:
                    errores[pregunta.id] = (
                        "Seleccione un valor válido."
                    )

                datos_respuestas[pregunta.id] = {
                    "tipo": "texto",
                    "valor": valor,
                }

            else:

                valor = request.POST.get(
                    clave,
                    ""
                ).strip()

                if (
                    pregunta.obligatoria
                    and not valor
                ):
                    errores[pregunta.id] = (
                        "Esta pregunta es obligatoria."
                    )

                datos_respuestas[pregunta.id] = {
                    "tipo": "texto",
                    "valor": valor,
                }

        if not errores:

            with transaction.atomic():

                usuario = request.user

                if (
                    encuesta.modalidad
                    == Encuesta.Modalidad.ANONIMA
                ):
                    usuario = None

                participacion = (
                    Participacion.objects.create(
                        encuesta=encuesta,
                        usuario=usuario,
                        completada=True
                    )
                )

                for pregunta in preguntas:

                    dato = datos_respuestas[
                        pregunta.id
                    ]

                    respuesta = (
                        Respuesta.objects.create(
                            participacion=participacion,
                            pregunta=pregunta,
                            texto=(
                                dato["valor"]
                                if dato["tipo"]
                                == "texto"
                                else ""
                            )
                        )
                    )

                    if dato["tipo"] == "opciones":

                        respuesta.opciones.set(
                            dato["valor"]
                        )

                    elif (
                        dato["tipo"]
                        == "opcion"
                        and dato["valor"]
                    ):

                        respuesta.opciones.add(
                            dato["valor"]
                        )

            return redirect(
                "respuesta_enviada"
            )

    return render(
        request,
        "respuestas/responder_encuesta.html",
        {
            "encuesta": encuesta,
            "preguntas": preguntas,
            "errores": errores,
        }
    )


@rol_requerido(
    Usuario.Rol.ENCUESTADO
)
def respuesta_enviada(request):

    return render(
        request,
        "respuestas/respuesta_enviada.html"
    )
