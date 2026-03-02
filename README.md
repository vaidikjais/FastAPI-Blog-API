# FastAPI Blog API

A layered FastAPI project with JWT authentication, SQLAlchemy ORM, and SQLite storage.

## Tech Stack

- FastAPI
- SQLAlchemy
- Pydantic
- JWT (`python-jose`)
- Password hashing (`pwdlib` with Argon2)
- SQLite (default)

## Project Structure

```text
app/
  controller/   # API route handlers
  service/      # Business logic
  repository/   # DB access
  model/        # SQLAlchemy models
  schema/       # Pydantic schemas
  database.py   # Engine/session/table creation
  security.py   # JWT + password hash utilities
  main.py       # App entry point
```

## Requirements

- Python 3.10+ (your current virtual environment uses Python 3.13)
- `pip`

## Setup

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies.

```bash
python3 -m venv fastapi-env
source fastapi-env/bin/activate
pip install -r requirements.txt
```

## Run the API

From the repository root:

```bash
uvicorn app.main:app --reload
```

App URLs:

- API base: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Environment Variables

The app works without custom environment variables, but for production/security you should set:

- `SECRET_KEY` (required for secure JWT signing)
- `JWT_ALGORITHM` (default: `HS256`)
- `ACCESS_TOKEN_EXPIRE_MINUTES` (default: `30`)

Example:

```bash
export SECRET_KEY="replace-with-a-long-random-secret"
export JWT_ALGORITHM="HS256"
export ACCESS_TOKEN_EXPIRE_MINUTES="30"
```

## Database

- Default DB URL: `sqlite:///./blog.db`
- Tables are auto-created on startup (`create_tables()` in `app/main.py`).

## API Endpoints

### Auth

- `POST /auth/login` — login with email/password, returns JWT token
- `GET /auth/me` — return current authenticated user

### Users

- `POST /users` — create user
- `GET /users/{user_id}` — get user by ID

### Blogs

- `POST /blogs` — create blog
- `GET /blogs` — list all blogs
- `GET /blogs/{blog_id}` — get blog by ID
- `PUT /blogs/{blog_id}` — update blog
- `DELETE /blogs/{blog_id}` — delete blog

## Authentication Flow

1. Login using `POST /auth/login`.
2. Copy `access_token` from response.
3. Send token in header:

```http
Authorization: Bearer <access_token>
```

## cURL Examples

### Login

```bash
curl -X POST "http://127.0.0.1:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"your_password"}'
```

### Get Current User

```bash
curl "http://127.0.0.1:8000/auth/me" \
  -H "Authorization: Bearer <access_token>"
```

### Create Blog

```bash
curl -X POST "http://127.0.0.1:8000/blogs" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{"title":"My first post","body":"Hello world"}'
```

## Important Note

In the current implementation, `users` and `blogs` routers are included with a global dependency on `get_current_user` in `app/main.py`.

This means user creation (`POST /users`) also requires a valid token. If you need open signup, remove or adjust the global dependency for the `users` router.

## Ready for Git Push Checklist

- Ensure `fastapi-env/` is in `.gitignore` (do not push virtualenv).
- Ensure `blog.db` is ignored unless you intentionally version local DB data.
- Keep secrets out of git history (`SECRET_KEY` should never be committed).

Suggested `.gitignore` entries:

```gitignore
fastapi-env/
__pycache__/
*.pyc
blog.db
.env
```

## License

Add your preferred license in a `LICENSE` file if this repository is public.
