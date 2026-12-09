**Plataforma de Encuestas - Insight Research**

Proyecto desarrollado para la asignatura de Ingeniería de Software.

La idea del sistema es centralizar la creación y aplicación de encuestas para Insight Research, permitiendo trabajar con distintos tipos de usuarios, encuestas anónimas o identificadas, grupos de participantes y diferentes tipos de preguntas.

**Integrantes**

- Tiare Chaperón
- Shanttal Montero

**Tecnologías utilizadas**

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap
- Git
- GitHub

**Roles del sistema**

El sistema trabaja con cuatro roles principales:

- **Administrador:** gestiona usuarios, roles, encuestas, preguntas y grupos de participantes.
- **Analista:** revisa los resultados obtenidos en las encuestas y trabaja con los reportes.
- **Cliente:** revisa reportes y consulta los informes finales.
- **Encuestado:** consulta y responde las encuestas que tiene disponibles.

**Funcionalidades desarrolladas**

Actualmente se encuentran implementadas las siguientes funciones:

- Inicio y cierre de sesión.
- Control de acceso según el rol del usuario.
- Gestión de usuarios y roles.
- Creación y edición de encuestas.
- Encuestas anónimas e identificadas.
- Definición de fechas de inicio y término.
- Activación y desactivación de encuestas.
- Creación de grupos de participantes.
- Restricción de encuestas según grupo.
- Creación de preguntas.
- Preguntas de texto abierto.
- Preguntas de opción múltiple.
- Preguntas de selección única.
- Escala Likert.
- Registro de respuestas.
- Validación de preguntas obligatorias.
- Persistencia de datos.
- Validación de fechas.
- Restricción de acceso según permisos.

Las funcionalidades relacionadas con análisis de resultados y generación, revisión y consulta de reportes continúan en desarrollo.

**Estructura del proyecto**

El proyecto se encuentra dividido principalmente en las siguientes aplicaciones:

- usuarios
- encuestas
- respuestas
- reportes
- config

También se utilizan las siguientes carpetas:

- docs/arquitectura
- docs/entregas_anteriores
- evidencias/administrador
- evidencias/encuestado
- evidencias/seguridad
- evidencias/pruebas
- templates
- static

La carpeta docs contiene la documentación relacionada con el proyecto.

La carpeta evidencias contiene capturas utilizadas para demostrar el funcionamiento, las validaciones y las medidas de seguridad implementadas.

**Seguridad**

Durante el desarrollo se implementaron diferentes medidas de seguridad:

- Autenticación de usuarios mediante Django.
- Contraseñas protegidas mediante los mecanismos de hashing de Django.
- Control de acceso según rol.
- Protección CSRF en formularios.
- Validación de datos ingresados.
- Sesiones con duración limitada.
- Variables sensibles almacenadas mediante un archivo .env.
- Archivo .env excluido del repositorio.
- Configuración preparada para HTTPS en producción.
- Protección contra acceso a funciones correspondientes a otros roles.
- Protección contra clickjacking.
- Uso de Django ORM para las operaciones con la base de datos.

**Cómo ejecutar el proyecto**

1. Clonar el repositorio desde GitHub.

git clone https://github.com/TiareChaperon/plataforma-encuestas-insight-research.git

2. Entrar a la carpeta del proyecto.

cd plataforma-encuestas-insight-research

3. Crear el entorno virtual.

python -m venv .venv

4. Activar el entorno virtual en Windows.

.venv\Scripts\Activate.ps1

5. Instalar las dependencias.

pip install -r requirements.txt

6. Crear un archivo llamado .env en la raíz del proyecto utilizando .env.example como referencia.

El archivo debe contener las variables DJANGO_SECRET_KEY y DJANGO_DEBUG.

7. Ejecutar las migraciones.

python manage.py migrate

8. Crear un superusuario si es necesario.

python manage.py createsuperuser

9. Iniciar el servidor.

python manage.py runserver

La aplicación quedará disponible localmente en:

http://127.0.0.1:8000/

**Documentación**

La documentación correspondiente a entregas anteriores se encuentra en:

docs/entregas_anteriores/

El documento y el diagrama de arquitectura se almacenan en:

docs/arquitectura/

**Estado del proyecto**

El prototipo se encuentra en desarrollo.

Actualmente se encuentran implementadas las funcionalidades relacionadas con administración de usuarios, creación y gestión de encuestas, grupos de participantes y registro de respuestas.

Las funcionalidades de análisis de resultados y gestión de reportes continúan en desarrollo y corresponden a la siguiente etapa del proyecto.
