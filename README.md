# Task Planner

Task Planner is a small Django web service for managing tasks with basic CRUD features.

## Tech Stack

- Frontend: HTML, CSS, JavaScript, Bootstrap
- Backend: Python, Django
- Database: SQLite

## Quick Start

These steps are for Windows PowerShell.

### 1. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Apply database migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 4. Run the development server

```powershell
python manage.py runserver
```

Open the app in your browser at:

```text
http://127.0.0.1:8000/
```

## Features

- Create a task with text and date
- View the full task list
- Mark a task as completed
- Delete a task

## Project Structure

- `manage.py` - Django command entry point
- `task_planner/` - project settings and root URLs
- `tasks/` - main app with models, views, URLs, static files, and templates
- `templates/` - shared templates directory

## Optional Admin Panel

You can also create a superuser and use the Django admin panel:

```powershell
python manage.py createsuperuser
```

When Django asks for the username, email, and password, enter your own values. There is no hardcoded default username.

Then open:

```text
http://127.0.0.1:8000/admin/
```

## Local Accounts

Email verification is disabled in this local build so registration works immediately.
There are no pre-seeded demo users in the database now; create a new account from the UI or use your own superuser.

If you want a quick test login, use these local demo accounts:

- `test1` / `testpass1`
- `test2` / `testpass2`

Both accounts are local-only demo users for this workspace.

## Architecture Notes

### Frontend and Backend Interaction

The project uses asynchronous requests with the Fetch API, not full page reloads for each action. The homepage loads the current task list from `GET /api/tasks/`, sends new tasks to `POST /api/tasks/create/`, marks tasks as completed with `PATCH /api/tasks/<id>/complete/`, and deletes tasks with `DELETE /api/tasks/<id>/delete/`. The DOM is updated on the client side after each response.

### View Type

The project uses Function-Based Views (FBVs) in `tasks/views.py`. This was chosen because the CRUD flow is small, explicit, and easy to follow. For a compact task planner, FBVs keep the code direct and make the request/response logic easy to trace without the extra structure of class-based views.

### Security and Validation

CSRF protection is handled in two places. The template includes `{% csrf_token %}` and the client-side JavaScript sends the `X-CSRFToken` header with mutating requests. This protects the create, update, and delete actions from CSRF attacks.

Validation is also applied on both the client and server. The client prevents empty submissions before sending a request. On the server, `task_create_api` rejects missing text or date values and also validates that the date can be parsed correctly. The task text is stored in a `CharField(max_length=255)`, so the model itself also limits the maximum length.

### Static Files in Django

In development, Django serves static files through the staticfiles app configuration. The app static files live in `tasks/static/tasks/`, and the template loads them with `{% static %}`. Bootstrap is loaded from a CDN, while the custom stylesheet and JavaScript are served by Django during local development.

For production, you would typically set `STATIC_ROOT`, run `python manage.py collectstatic`, and configure a web server such as Nginx or a platform-specific static file handler to serve the collected assets.

### Database Scalability

The current database backend is SQLite and is configured in `task_planner/settings.py` under the `DATABASES` setting. To switch to PostgreSQL later, the main change will be in that same settings block: update the `ENGINE`, database name, user, password, host, and port. You would also need to install the PostgreSQL driver package, such as `psycopg` or `psycopg2-binary`.

In practice, you would not need to rewrite the models for this change. After updating the settings, you would run migrations against the new database.

### Plan for Adding Users

If user accounts are added later, the `Task` model should gain a `ForeignKey` to Django's `User` model, for example `owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')`.

The views would then filter tasks by `request.user`, and task creation would automatically attach the current logged-in user as the owner. Listing, updating, and deleting would only operate on tasks belonging to that user. In addition, the relevant endpoints should be protected with authentication checks such as `login_required` or `request.user.is_authenticated` validation.

This change would make the task list private per user without changing the core CRUD shape of the app.
