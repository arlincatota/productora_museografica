# Productora de Contenidos Museográficos

Sistema desarrollado con Django, Bootstrap 5, AdminHMD y SweetAlert2.

Permite registrar, listar, editar y eliminar diseñadores, museos y módulos interactivos.

Cada módulo tiene un único diseñador responsable y un único museo destinatario. El sistema impide eliminar diseñadores o museos con módulos asignados.

## Requisitos

- Python compatible con la versión de Django indicada en requirements.txt.
- Git.
- Conexión a internet para instalar dependencias y cargar SweetAlert2.

## Instalación en Linux

Clonar el repositorio y entrar en su carpeta:

```bash
git clone URL_DEL_REPOSITORIO
cd productora_museografica
```

Crear y activar el entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instalar dependencias:

```bash
python -m pip install -r requirements.txt
```

Definir una clave local para esta sesión:

```bash
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(50))')"
```

Crear las tablas:

```bash
python manage.py migrate
```

Crear un administrador:

```bash
python manage.py createsuperuser
```

Iniciar el servidor:

```bash
python manage.py runserver
```

Abrir http://127.0.0.1:8000/

El administrador está disponible en http://127.0.0.1:8000/admin/

La base de datos no se incluye. Registrar primero diseñadores y museos; después, los módulos.

Esta configuración es para desarrollo local.

## Autor

Arlin Michael Catota Gómez

## Créditos

Plantilla AdminHMD desarrollada por Md. Hasan Mahmud y distribuida por ThemeWagon. Se conservan los créditos y archivos originales de la plantilla.

https://github.com/HasanMahmudDev
https://themewagon.com/themes/adminhmd/