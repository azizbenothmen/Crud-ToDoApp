# Task Workspace (ToDo)

A full-stack ToDo application built with **Django**, **Django REST Framework**, and **PostgreSQL**, paired with a modern single-page web interface for managing tasks.

## Features

- **Task Management (CRUD)**: Create, view, update, and delete tasks via a REST API and web UI.
- **Status Tracking**: Organize tasks across `Pending`, `In Progress`, and `Completed` states with live count cards.
- **Filtering & Search**: Filter tasks by status or search them directly in the workspace toolbar.
- **Interactive UI**: Delete confirmation modal and toast notifications for API actions.
- **Logging**: Rotating file logger configured for the `ToDo` app (`logs/app.log`).

## Tech Stack

- **Backend**: Django, Django REST Framework
- **Database**: PostgreSQL
- **Configuration**: `python-dotenv` (`.env` environment variables)
- **Frontend**: HTML, CSS, vanilla JavaScript (served from `templates/index.html`)

## Project Structure

```text
ToDo/
├── Task/
│   └── urls.py          # Task API route definitions
├── migrations/          # Django database migrations
├── templates/
│   └── index.html       # Task Workspace web interface
├── asgi.py
├── models.py            # `task` model definition
├── serializers.py       # `TaskSerializer`
├── settings.py          # Project settings (DB, apps, logging)
├── urls.py              # Root URL configuration
├── view.py              # Home view and `TaskViewSet`
└── wsgi.py
```

## Setup & Installation

### 1. Prerequisites

- Python 3.x
- PostgreSQL running locally or remotely

### 2. Install Dependencies

From the project root (the directory containing `manage.py`):

```bash
pip install django djangorestframework psycopg2-binary python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the project root with your PostgreSQL credentials:

```env
POSTGRES_NAME=your_db_name
POSTGRES_USER=your_db_user
POSTGRES_PASSWORD=your_db_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

> Make sure the `logs/` directory exists in the project root so the rotating file logger can write to `logs/app.log`.

### 4. Run Migrations

```bash
python manage.py migrate
```

### 5. Start the Development Server

```bash
python manage.py runserver
```

Then open:

- Web UI: `http://127.0.0.1:8000/`
- Django Admin: `http://127.0.0.1:8000/admin/`

## Run with Docker Compose

From the repository root (the directory containing `compose.yml`, `Dockerfile`, and `.env`):

```bash
docker compose up --build
```

This starts two services defined in `compose.yml`:

- **`postgres`** (`postgres:16-alpine`): PostgreSQL database with persistent volume `pgdata` and a healthcheck.
- **`web`**: Builds from `Dockerfile`, waits for `postgres` to be healthy, runs `python manage.py migrate`, and starts Django on `http://127.0.0.1:8000/`.

Useful commands:

```bash
# Run in the background
docker compose up -d --build

# View logs
docker compose logs -f

# Stop containers
docker compose down

# Stop containers and remove database volume
docker compose down -v
```

> **Note:** In the `.env` file used by Docker Compose, set `POSTGRES_HOST=postgres` so Django connects to the Compose database service. Also note two configuration quirks in the current parent `compose.yml` / `Dockerfile`:
> - `Dockerfile` sets `WORKDIR /code`, while `compose.yml` mounts `.:/app`.
> - The `postgres` image initializes the database from `POSTGRES_DB` (whereas `settings.py` and the healthcheck reference `POSTGRES_NAME`).

## API Reference

Base URL: `/api/`

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/` | List all tasks (newest first, ordered by `-id`). |
| `POST` | `/api/` | Create a new task. |
| `PUT` / `PATCH` | `/api/task/<id>/update/` | Update an existing task by ID. |
| `DELETE` | `/api/task/<id>/delete/` | Delete a task by ID. |

### Task Schema

```json
{
  "id": 1,
  "nameTask": "Implement authentication",
  "description": "Add token-based auth endpoints",
  "status": "Pending"
}
```

- `nameTask` (`string`, max 255 chars) — required when creating a task.
- `description` (`string`, optional) — defaults to `""`.
- `status` (`string`, max 50 chars, optional) — defaults to `"Pending"`.

### Example Requests

**Create a task**

```bash
curl -X POST http://127.0.0.1:8000/api/ \
  -H "Content-Type: application/json" \
  -d '{"nameTask": "Write README", "description": "Document setup and API", "status": "In Progress"}'
```

**Update a task**

```bash
curl -X PATCH http://127.0.0.1:8000/api/task/1/update/ \
  -H "Content-Type: application/json" \
  -d '{"status": "Completed"}'
```

**Delete a task**

```bash
curl -X DELETE http://127.0.0.1:8000/api/task/1/delete/
```
