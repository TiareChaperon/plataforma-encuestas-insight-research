# Plataforma de Encuestas - Insight Research

Proyecto desarrollado para la asignatura de Ingeniería de Software.

La idea del sistema es centralizar la creación y aplicación de encuestas para Insight Research, permitiendo trabajar con distintos tipos de usuarios, encuestas anónimas o identificadas, grupos de participantes y diferentes tipos de preguntas.

## Integrantes

- Tiare Chaperón
- Shanttal Montero

## Tecnologías utilizadas

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap
- Git y GitHub

## Roles del sistema

El sistema trabaja con cuatro roles:

- **Administrador:** gestiona usuarios, roles, encuestas, preguntas y grupos.
- **Analista:** revisa resultados y trabaja con los reportes.
- **Cliente:** revisa reportes e informes finales.
- **Encuestado:** consulta y responde las encuestas que tiene disponibles.

## Funcionalidades desarrolladas

Actualmente se encuentra implementado:

- Inicio y cierre de sesión.
- Control de acceso según rol.
- Gestión de usuarios.
- Creación y edición de encuestas.
- Encuestas anónimas e identificadas.
- Fechas de inicio y término.
- Creación de grupos de participantes.
- Restricción de encuestas según grupo.
- Creación de preguntas.
- Preguntas de texto abierto.
- Opción múltiple.
- Selección única.
- Escala Likert.
- Registro de respuestas.
- Validación de preguntas obligatorias.
- Persistencia de los datos.

Las funciones relacionadas con análisis de resultados y reportes continúan en desarrollo.

## Estructura del proyecto

Las principales aplicaciones de Django son:

- usuarios/
- encuestas/
- respuestas/
- reportes/

Además, el proyecto contiene las carpetas:

- docs/arquitectura/
- docs/entregas_anteriores/
- evidencias/administrador/
- evidencias/encuestado/
- evidencias/seguridad/
- evidencias/pruebas/

En `docs` se guarda la documentación del proyecto y en `evidencias` las capturas utilizadas para demostrar el funcionamiento del prototipo.

## Seguridad

Se implementaron algunas medidas básicas de seguridad, entre ellas:

- Autenticación de usuarios.
- Contraseñas protegidas por Django.
- Control de acceso según rol.
- Protección CSRF en formularios.
- Validación de datos ingresados.
- Sesiones con duración limitada.
- Variables sensibles almacenadas en un archivo `.env`.
- `.env` excluido del repositorio.
- Configuración preparada para utilizar HTTPS en producción.

## Cómo ejecutar el proyecto

1. Clonar el repositorio:

`git clone https://github.com/TiareChaperon/plataforma-encuestas-insight-research.git`

2. Entrar a la carpeta del proyecto:

`cd plataforma-encuestas-insight-research`

3. Crear el entorno virtual:

`python -m venv .venv`

4. Activar el entorno virtual en Windows:

`.venv\Scripts\Activate.ps1`

5. Instalar las dependencias:

`pip install -r requirements.txt`

6. Crear un archivo `.env` utilizando `.env.example` como referencia.

El archivo debe contener las variables `DJANGO_SECRET_KEY` y `DJANGO_DEBUG`.

7. Ejecutar las migraciones:

`python manage.py migrate`

8. Crear un superusuario si es necesario:

`python manage.py createsuperuser`

9. Iniciar el servidor:

`python manage.py runserver`

La aplicación quedará disponible en:

`http://127.0.0.1:8000/`

## Documentación

La documentación anterior del proyecto se encuentra en `docs/entregas_anteriores/
