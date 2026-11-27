# Actividad formativa — Semana 18

Aplicación web individual en Django con una página de inicio pública y secciones privadas protegidas por inicio de sesión.

## Requisitos

- Python 3.12 o posterior.
- Django 6.1.3 (compatible con Python 3.14).

## Preparar en Windows

Abre una terminal en la carpeta del proyecto y ejecuta:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Luego abre `http://127.0.0.1:8000/` en el navegador. Para detener el servidor, pulsa `Ctrl+C` en la terminal.

## Cómo probar la navegación

- Inicio público: `/`
- Crear una cuenta: `/cuenta/crear/`
- Iniciar sesión: `/cuenta/ingresar/`
- Panel privado: `/panel/`
- Servicios privados: `/servicios/`
- Acerca de privado: `/acerca/`

Si una persona sin sesión intenta abrir una sección privada, Django la envía al formulario de inicio de sesión. Después de registrarse, inicia sesión automáticamente.

## Tecnologías

- Django y su sistema integrado de usuarios y sesiones.
- SQLite, la base de datos local predeterminada.
- HTML y CSS adaptable a pantallas pequeñas.

Este proyecto está preparado para desarrollo local. Para publicarlo en un servidor real hay que configurar el alojamiento y los ajustes de seguridad de producción.
