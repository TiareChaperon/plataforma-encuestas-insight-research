from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from encuestas.models import (
    Encuesta,
    Pregunta,
)
from respuestas.models import (
    Participacion,
    Respuesta,
)
from usuarios.models import Usuario
from usuarios.views import rol_requerido

from .forms import (
    ReporteForm,
    RevisionReporteForm,
)
from .models import Reporte


# ======================================================
# RF-05: ANÁLISIS DE RESULTADOS (ANALISTA)
# ======================================================

@rol_requerido(Usuario.Rol.ANALISTA)
def lista_encuestas_analisis(request):

    encuestas = (
        Encuesta.objects
        .annotate(
            total_participaciones=Count(
                "participaciones",
                filter=Q(participaciones__completada=True),
            )
        )
        .order_by("-creada_en")
    )

    return render(
        request,
        "reportes/lista_encuestas_analisis.html",
        {
            "encuestas": encuestas,
        },
    )


@rol_requerido(Usuario.Rol.ANALISTA)
def analizar_resultados(request, encuesta_id):

    encuesta = get_object_or_404(
        Encuesta,
        id=encuesta_id,
    )

    total_participaciones = Participacion.objects.filter(
        encuesta=encuesta,
        completada=True,
    ).count()

    preguntas = (
        encuesta.preguntas
        .prefetch_related("opciones")
        .order_by("orden", "id")
    )

    analisis_preguntas = []

    for pregunta in preguntas:

        respuestas_qs = Respuesta.objects.filter(
            pregunta=pregunta,
            participacion__completada=True,
        ).select_related("participacion__usuario")

        total_respuestas = respuestas_qs.count()

        item = {
            "pregunta": pregunta,
            "total_respuestas": total_respuestas,
            "opciones": [],
            "likert": None,
            "textos": [],
        }

        if pregunta.tipo in [
            Pregunta.Tipo.SELECCION_UNICA,
            Pregunta.Tipo.OPCION_MULTIPLE,
        ]:
            for opcion in pregunta.opciones.all():
                cantidad = respuestas_qs.filter(
                    opciones=opcion
                ).count()
                porcentaje = (
                    round((cantidad / total_respuestas) * 100, 1)
                    if total_respuestas > 0
                    else 0
                )
                item["opciones"].append(
                    {
                        "texto": opcion.texto,
                        "cantidad": cantidad,
                        "porcentaje": porcentaje,
                    }
                )

        elif pregunta.tipo == Pregunta.Tipo.ESCALA_LIKERT:
            etiquetas_likert = {
                "1": "1 - Muy en desacuerdo",
                "2": "2 - En desacuerdo",
                "3": "3 - Neutral",
                "4": "4 - De acuerdo",
                "5": "5 - Muy de acuerdo",
            }
            conteos = {str(n): 0 for n in range(1, 6)}
            suma_valores = 0
            validos = 0

            for resp in respuestas_qs:
                val = resp.texto.strip()
                if val in conteos:
                    conteos[val] += 1
                    suma_valores += int(val)
                    validos += 1

            promedio = (
                round(suma_valores / validos, 2)
                if validos > 0
                else 0
            )

            distribucion = []
            for nivel in ["1", "2", "3", "4", "5"]:
                cant = conteos[nivel]
                pct = (
                    round((cant / validos) * 100, 1)
                    if validos > 0
                    else 0
                )
                distribucion.append(
                    {
                        "nivel": nivel,
                        "etiqueta": etiquetas_likert[nivel],
                        "cantidad": cant,
                        "porcentaje": pct,
                    }
                )

            item["likert"] = {
                "promedio": promedio,
                "validos": validos,
                "distribucion": distribucion,
            }

        else:  # TEXTO_ABIERTO
            for resp in respuestas_qs:
                texto_limpio = resp.texto.strip()
                if texto_limpio:
                    autor = (
                        resp.participacion.usuario.username
                        if (
                            encuesta.modalidad == Encuesta.Modalidad.IDENTIFICADA
                            and resp.participacion.usuario
                        )
                        else "Anónimo"
                    )
                    item["textos"].append(
                        {
                            "texto": texto_limpio,
                            "autor": autor,
                            "fecha": resp.participacion.fecha_envio,
                        }
                    )

        analisis_preguntas.append(item)

    return render(
        request,
        "reportes/analizar_resultados.html",
        {
            "encuesta": encuesta,
            "total_participaciones": total_participaciones,
            "analisis_preguntas": analisis_preguntas,
        },
    )


# ======================================================
# RF-06: GESTIÓN DE REPORTES EJECUTIVOS (ANALISTA)
# ======================================================

@rol_requerido(Usuario.Rol.ANALISTA)
def gestionar_reportes(request):

    reportes = (
        Reporte.objects
        .select_related("encuesta", "creado_por")
        .order_by("-actualizado_en")
    )

    return render(
        request,
        "reportes/gestionar_reportes.html",
        {
            "reportes": reportes,
        },
    )


@rol_requerido(Usuario.Rol.ANALISTA)
def crear_reporte(request):

    encuesta_inicial = request.GET.get("encuesta")

    if request.method == "POST":
        form = ReporteForm(request.POST)
        if form.is_valid():
            reporte = form.save(commit=False)
            reporte.creado_por = request.user
            reporte.save()
            return redirect("gestionar_reportes")
    else:
        initial = {}
        if encuesta_inicial:
            initial["encuesta"] = encuesta_inicial
        form = ReporteForm(initial=initial)

    return render(
        request,
        "reportes/form_reporte.html",
        {
            "form": form,
            "accion": "Crear reporte ejecutivo",
        },
    )


@rol_requerido(Usuario.Rol.ANALISTA)
def editar_reporte(request, reporte_id):

    reporte = get_object_or_404(
        Reporte,
        id=reporte_id,
    )

    if reporte.estado == Reporte.Estado.APROBADO:
        raise PermissionDenied(
            "Un reporte aprobado no puede ser modificado."
        )

    if request.method == "POST":
        form = ReporteForm(
            request.POST,
            instance=reporte,
        )
        if form.is_valid():
            form.save()
            return redirect("gestionar_reportes")
    else:
        form = ReporteForm(instance=reporte)

    return render(
        request,
        "reportes/form_reporte.html",
        {
            "form": form,
            "reporte": reporte,
            "accion": "Editar reporte ejecutivo",
        },
    )


# ======================================================
# RF-07: REVISIÓN Y APROBACIÓN DE REPORTES (CLIENTE)
# ======================================================

@rol_requerido(Usuario.Rol.CLIENTE)
def revisar_reportes(request):

    reportes = (
        Reporte.objects
        .filter(estado=Reporte.Estado.EN_REVISION)
        .select_related("encuesta", "creado_por")
        .order_by("-actualizado_en")
    )

    return render(
        request,
        "reportes/revisar_reportes.html",
        {
            "reportes": reportes,
        },
    )


@rol_requerido(Usuario.Rol.CLIENTE)
def detalle_revision_reporte(request, reporte_id):

    reporte = get_object_or_404(
        Reporte.objects.select_related("encuesta", "creado_por"),
        id=reporte_id,
    )

    if reporte.estado != Reporte.Estado.EN_REVISION:
        raise PermissionDenied(
            "Este reporte no se encuentra disponible para revisión."
        )

    if request.method == "POST":
        form = RevisionReporteForm(request.POST)
        if form.is_valid():
            accion = form.cleaned_data["accion"]
            observaciones = form.cleaned_data["observaciones_cliente"].strip()

            if accion == "APROBAR":
                reporte.estado = Reporte.Estado.APROBADO
                reporte.observaciones_cliente = observaciones
            else:
                reporte.estado = Reporte.Estado.BORRADOR
                reporte.observaciones_cliente = observaciones

            reporte.save()
            return redirect("revisar_reportes")
    else:
        form = RevisionReporteForm()

    return render(
        request,
        "reportes/detalle_revision_reporte.html",
        {
            "reporte": reporte,
            "form": form,
        },
    )


# ======================================================
# RF-08: CONSULTA DE INFORMES APROBADOS (CLIENTE)
# ======================================================

@rol_requerido(Usuario.Rol.CLIENTE)
def informes_aprobados(request):

    reportes = (
        Reporte.objects
        .filter(estado=Reporte.Estado.APROBADO)
        .select_related("encuesta", "creado_por")
        .order_by("-actualizado_en")
    )

    return render(
        request,
        "reportes/informes_aprobados.html",
        {
            "reportes": reportes,
        },
    )


@rol_requerido(Usuario.Rol.CLIENTE)
def detalle_informe_aprobado(request, reporte_id):

    reporte = get_object_or_404(
        Reporte.objects.select_related("encuesta", "creado_por"),
        id=reporte_id,
        estado=Reporte.Estado.APROBADO,
    )

    return render(
        request,
        "reportes/detalle_informe_aprobado.html",
        {
            "reporte": reporte,
        },
    )