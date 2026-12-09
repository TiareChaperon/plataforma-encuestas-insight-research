from functools import wraps

from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from .models import Usuario


class InicioSesionView(LoginView):
    template_name = "usuarios/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("inicio")


def rol_requerido(*roles):
    def decorador(vista):
        @wraps(vista)
        @login_required
        def wrapper(request, *args, **kwargs):
            if request.user.rol not in roles:
                raise PermissionDenied

            return vista(request, *args, **kwargs)

        return wrapper

    return decorador


@login_required
def inicio(request):

    if request.user.rol == Usuario.Rol.ADMINISTRADOR:
        return redirect("panel_admin")

    if request.user.rol == Usuario.Rol.ANALISTA:
        return redirect("panel_analista")

    if request.user.rol == Usuario.Rol.CLIENTE:
        return redirect("panel_cliente")

    if request.user.rol == Usuario.Rol.ENCUESTADO:
        return redirect("panel_encuestado")

    raise PermissionDenied


@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def panel_admin(request):
    return render(
        request,
        "usuarios/panel_admin.html"
    )


@rol_requerido(Usuario.Rol.ANALISTA)
def panel_analista(request):
    return render(
        request,
        "usuarios/panel_analista.html"
    )


@rol_requerido(Usuario.Rol.CLIENTE)
def panel_cliente(request):
    return render(
        request,
        "usuarios/panel_cliente.html"
    )


@rol_requerido(Usuario.Rol.ENCUESTADO)
def panel_encuestado(request):
    return render(
        request,
        "usuarios/panel_encuestado.html"
    )
