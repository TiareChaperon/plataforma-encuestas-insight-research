# Plataforma de Encuestas en Línea — Insight Research

Prototipo funcional desarrollado para la asignatura **Ingeniería de Software**, correspondiente a la Evaluación 4: Desarrollo de Prototipo y Diseño de Arquitectura de Software.

## Descripción

Insight Research requiere una plataforma centralizada para administrar estudios y encuestas en línea, permitiendo trabajar con encuestas anónimas o identificadas, restricciones por grupos de participantes, distintos tipos de preguntas y períodos de disponibilidad.

La plataforma contempla cuatro tipos de usuario:

- Administrador
- Analista
- Cliente
- Encuestado

Cada rol posee permisos y funcionalidades diferenciadas dentro del sistema.

## Funcionalidades implementadas

### Administrador

- Inicio de sesión.
- Gestión de usuarios y roles.
- Creación de encuestas.
- Edición de encuestas.
- Configuración de modalidad anónima o identificada.
- Configuración de fechas de inicio y término.
- Activación y desactivación de encuestas.
- Creación de grupos de participantes.
- Restricción de encuestas por grupos.
- Creación de preguntas.
- Tipos de pregunta:
  - Texto abierto.
  - Opción múltiple.
  - Selección única.
  - Escala Likert.
- Creación de alternativas para preguntas.

### Encuestado

- Consulta de encuestas disponibles.
- Validación de período de disponibilidad.
- Restricción de acceso según grupo.
- Respuesta de encuestas.
- Registro persistente de respuestas.
- Soporte para encuestas anónimas e identificadas.
- Validación de preguntas obligatorias.

### Analista

El módulo se encuentra preparado para incorporar:

- Análisis de resultados.
- Generación de reportes ejecutivos.

### Cliente

El módulo se encuentra preparado para incorporar:

- Revisión y aprobación de reportes.
- Consulta de informes y análisis finales.

## Tecnologías utilizadas

- Python
- Django 6.1
- SQLite
- HTML5
- CSS3
- Bootstrap 5
- Git
- GitHub

## Arquitectura del proyecto

El prototipo utiliza una arquitectura modular basada en Django.

Los módulos principales son:

```text
usuarios/
encuestas/
respuestas/
reportes/
```

Cada aplicación concentra responsabilidades específicas del sistema.

La interfaz utiliza templates de Django y una plantilla base compartida para mantener navegación y diseño consistentes.

La persistencia se realiza mediante Django ORM y SQLite durante el desarrollo del prototipo.

La documentación detallada de arquitectura se encuentra en:

```text
docs/arquitectura/
```

## Seguridad

El prototipo incorpora medidas de seguridad como:

- Autenticación mediante Django.
- Contraseñas almacenadas mediante hashing.
- Control de acceso basado en roles.
- Protección CSRF.
- Validación de formularios.
- Uso de Django ORM para acceso a datos.
- Protección contra carga en iframes.
- Cookies de sesión protegidas.
- Expiración de sesión después de 30 minutos.
- Configuración preparada para HTTPS en producción.
- Variables sensibles almacenadas mediante variables de entorno.
- Archivo `.env` excluido del repositorio.

El archivo `.env.example` documenta las variables necesarias sin exponer información sensible.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/TiareChaperon/plataforma-encuestas-insight-research.git
```

### 2. Ingresar al proyecto

```bash
cd plataforma-encuestas-insight-research
```

### 3. Crear entorno virtual

```bash
python -m venv .venv
```

### 4. Activar entorno virtual

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 6. Crear archivo `.env`

Utilizar `.env.example` como referencia.

Ejemplo:

```env
DJANGO_SECRET_KEY=tu_clave_secreta
DJANGO_DEBUG=True
```

### 7. Ejecutar migraciones

```bash
python manage.py migrate
```

### 8. Crear administrador

```bash
python manage.py createsuperuser
```

Después de crear el usuario, se debe asignar el rol **Administrador**.

### 9. Ejecutar el servidor

```bash
python manage.py runserver
```

Abrir:

```text
http://127.0.0.1:8000/
```

## Estructura principal

```text
plataforma-encuestas-insight-research/
│
├── config/
├── encuestas/
├── reportes/
├── respuestas/
├── usuarios/
├── static/
├── templates/
│
├── docs/
│   ├── arquitectura/
│   └── entregas_anteriores/
│
├── evidencias/
│   ├── administrador/
│   ├── encuestado/
│   ├── seguridad/
│   └── pruebas/
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Evidencias

Las evidencias del funcionamiento del prototipo se encuentran organizadas en:

```text
evidencias/
```

Incluyen capturas relacionadas con:

- Administración.
- Flujo del encuestado.
- Validaciones.
- Seguridad.
- Restricciones de acceso.

## Documentación

Las entregas anteriores del proyecto se almacenan en:

```text
docs/entregas_anteriores/
```

La documentación y el diagrama de arquitectura se almacenan en:

```text
docs/arquitectura/
```

## Integrantes

- Tiare Chaperón
- Shanttal Montero

## Trabajo colaborativo

El desarrollo se realiza mediante Git y GitHub.

La participación de los integrantes queda registrada mediante commits y contribuciones individuales en el repositorio.
