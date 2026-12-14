# Student Management System

A beginner-friendly Django application for managing student records. It uses Django's built-in authentication, SQLite locally, PostgreSQL on Vercel, Django templates, and Bootstrap.

## Features

- User registration with unique usernames and email addresses
- Django password validation and secure password hashing
- Login and POST-only logout
- Authenticated student dashboard and CRUD pages
- Student search by name or roll number
- Student phone numbers validated as 10-digit Indian mobile numbers, with optional +91 prefix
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

Locally, Django uses SQLite in `db.sqlite3`, created when migrations are applied. On Vercel, configure a persistent PostgreSQL provider and set its connection string as the `DATABASE_URL` project environment variable. The app selects PostgreSQL when `DATABASE_URL` exists and otherwise uses local SQLite. Vercel's serverless filesystem is not a persistent place to store SQLite data.

After connecting the PostgreSQL provider to the Vercel project, link the project with the Vercel CLI and apply the initial migrations to the production database:

```powershell
npx vercel@latest link
npx vercel@latest env run -e production -- .\.venv\Scripts\python.exe manage.py migrate
```

Select the Vercel project named `studentmnagement` when prompted. Keep the database URL in Vercel's environment settings; do not paste it into source code or commit it. The CLI command passes the production environment variable directly to Django without writing it to a file.

If model fields change, create a local migration and apply it locally:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Then apply the new migration to production with the `vercel env run` command above.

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

The local development `SECRET_KEY` fallback is not secure for deployment. Set `DJANGO_SECRET_KEY` to a generated secret in the hosting environment, set `DJANGO_DEBUG=False`, and configure `DJANGO_ALLOWED_HOSTS` before deployment. Do not publish production secrets or local SQLite data.

For Vercel, configure `DJANGO_SECRET_KEY` as a secret environment variable. `DJANGO_DEBUG` defaults to `False`; set it to `True` only for local debugging. The deployed domain is included in `ALLOWED_HOSTS`; add any additional hostnames as a comma-separated `DJANGO_ALLOWED_HOSTS` variable. Configure matching HTTPS origins in `DJANGO_CSRF_TRUSTED_ORIGINS` when using additional domains.
