# Notes API — Django REST Framework

A secure REST API for managing personal notes, built with **Python, Django, Django REST Framework and MySQL**. Each user can create, read, update, delete, search and pin their own notes. Authentication is supported through both **token auth** and **session auth**.

## Features

- Token + session authentication
- Full CRUD operations for notes
- Users can only access their own notes (owner-based permissions)
- Search by title/content (`?search=django`)
- Ordering (`?ordering=-updated_at`) and pagination (10 per page)
- Pin important notes to the top
- Django admin integration
- MySQL support via environment variables, SQLite fallback for quick demo
- Automated API tests

## Tech Stack

Python · Django · Django REST Framework · MySQL · REST API

## API Endpoints

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/api/auth/token/` | Get auth token (username + password) | No |
| GET | `/api/notes/` | List my notes (paginated, searchable) | Yes |
| POST | `/api/notes/` | Create a note | Yes |
| GET | `/api/notes/{id}/` | Get one note | Yes |
| PUT/PATCH | `/api/notes/{id}/` | Update a note | Yes |
| DELETE | `/api/notes/{id}/` | Delete a note | Yes |

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/auth/token/ -d "username=bala&password=yourpassword"
curl http://127.0.0.1:8000/api/notes/?search=django -H "Authorization: Token YOUR_TOKEN"
curl -X POST http://127.0.0.1:8000/api/notes/ -H "Authorization: Token YOUR_TOKEN" -H "Content-Type: application/json" -d "{\"title\": \"First note\", \"content\": \"Hello Django\"}"
```

## Setup

```bash
git clone https://github.com/balahardik05-cloud/django-notes-api.git
cd django-notes-api
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Using MySQL

```sql
CREATE DATABASE notes_db;
```

```bash
export DB_ENGINE=mysql DB_NAME=notes_db DB_USER=root DB_PASSWORD=yourpassword
python manage.py migrate
python manage.py runserver
```

Without `DB_ENGINE=mysql`, the project uses SQLite for a quick local demo.

## Run Tests

```bash
python manage.py test
```

## Project Structure

```
config/        Project settings, URLs, WSGI/ASGI
notes/         Models, serializers, viewsets, URLs, admin, tests
manage.py
requirements.txt
```

## Author

**Balasubramani D** — Full Stack Developer (Python, Django, React.js, MySQL)

- Portfolio: https://myportfolio-eight-henna-71.vercel.app/
- GitHub: https://github.com/balahardik05-cloud
- LinkedIn: https://www.linkedin.com/in/balasubramani-d-5a2b01398/
