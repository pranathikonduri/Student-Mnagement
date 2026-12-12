# Student Management System

A beginner-friendly Django application for managing student records. It uses Django's built-in authentication, SQLite, Django templates, and Bootstrap.

## Features

- User registration with unique usernames and email addresses
- Django password validation and secure password hashing
- Login and POST-only logout
- Authenticated student dashboard and CRUD pages
- Student search by name or roll number
- Unique student roll numbers and server-side form validation
- Django Admin support

## Requirements

- Python 3.12 or newer
- PowerShell on Windows (commands below use PowerShell syntax)

## Setup

Open PowerShell in the project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell prevents environment activation, run this once in the same window and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Visit `http://127.0.0.1:8000/` to register or log in. Visit `http://127.0.0.1:8000/admin/` to use Django Admin with the superuser created above.

## Database and migrations

The local SQLite database is `db.sqlite3` and is created when migrations are applied. If model fields change, create and apply a migration:

```powershell
python manage.py makemigrations
python manage.py migrate
```

## Tests

```powershell
python manage.py test students
```

## Project layout

- `config/`: project-wide settings and root URL configuration.
- `students/`: Student model, forms, views, routes, admin, tests, templates, and CSS.
- `manage.py`: Django command-line entry point.
- `requirements.txt`: Python package dependencies.

## Security notes

The local development `SECRET_KEY` fallback is not secure for deployment. Set `DJANGO_SECRET_KEY` to a generated secret in the hosting environment, set `DEBUG = False`, and configure `ALLOWED_HOSTS` before deployment. Do not publish production secrets or local SQLite data.
