from functools import wraps

from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from .forms import (
    CrearUsuarioForm,
    EditarUsuarioForm,
)
from .models import Usuario


# ======================================================
# LOGIN
# ======================================================

class InicioSesionView(LoginView):
    template_name = "usuarios/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return "/inicio/"


# ======================================================
# CONTROL DE ACCESO POR ROL
# ======================================================

def rol_requerido(*roles):

    def decorador(view_func):

        @wraps(view_func)
        @login_required
        def funcion_protegida(request, *args, **kwargs):

            if request.user.rol not in roles:
                raise PermissionDenied

            return view_func(
                request,
                *args,
                **kwargs,
            )

        return funcion_protegida

    return decorador


# ======================================================
# REDIRECCIÓN SEGÚN ROL
# ======================================================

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


# ======================================================
# PANELES
# ======================================================

@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def panel_admin(request):

    return render(
        request,
        "usuarios/panel_admin.html",
    )


@rol_requerido(Usuario.Rol.ANALISTA)
def panel_analista(request):

    return render(
        request,
        "usuarios/panel_analista.html",
    )


@rol_requerido(Usuario.Rol.CLIENTE)
def panel_cliente(request):

    return render(
        request,
        "usuarios/panel_cliente.html",
    )


@rol_requerido(Usuario.Rol.ENCUESTADO)
def panel_encuestado(request):

    return render(
        request,
        "usuarios/panel_encuestado.html",
    )


# ======================================================
# GESTIÓN DE USUARIOS
# ======================================================

@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def lista_usuarios(request):

    usuarios = Usuario.objects.all().order_by(
        "username"
    )

    return render(
        request,
        "usuarios/lista_usuarios.html",
        {
            "usuarios": usuarios,
        },
    )


@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def crear_usuario(request):

    if request.method == "POST":

        form = CrearUsuarioForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                "lista_usuarios"
            )

    else:

        form = CrearUsuarioForm()

    return render(
        request,
        "usuarios/crear_usuario.html",
        {
            "form": form,
        },
    )


@rol_requerido(Usuario.Rol.ADMINISTRADOR)
def editar_usuario(
    request,
    usuario_id,
):

    usuario = get_object_or_404(
        Usuario,
        id=usuario_id,
    )

    if request.method == "POST":

        form = EditarUsuarioForm(
            request.POST,
            instance=usuario,
        )

        if form.is_valid():

            form.save()

            return redirect(
                "lista_usuarios"
            )

    else:

        form = EditarUsuarioForm(
            instance=usuario
        )

    return render(
        request,
        "usuarios/editar_usuario.html",
        {
            "form": form,
            "usuario": usuario,
        },
    )


# ======================================================
# ERROR 403 - ACCESO DENEGADO
# ======================================================

def error_403(
    request,
    exception=None,
):

    return render(
        request,
        "403.html",
        status=403,
    )
