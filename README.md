# AuthApp

React/Vite pages backed by a FastAPI API and PostgreSQL user storage.

## Run locally

1. Make sure PostgreSQL is running and create a database named `authapp` (or use another database name in the URL).
2. Copy `backend/.env.example` to `backend/.env`. Set `DATABASE_URL` to your PostgreSQL connection string and set `JWT_SECRET_KEY` to a long random secret. The existing `backend/.env` is local configuration and should not be committed.
3. From `backend`, create/activate a Python virtual environment, then run `pip install -r requirements.txt` and `uvicorn main:app --reload`.
4. In another terminal, from `frontend`, run `npm install` and `npm run dev`.
5. Open the Vite URL (normally `http://localhost:5173`). Check the API and DB with `http://localhost:8000/` and `http://localhost:8000/db-check`.

The API creates the `users` table at startup from `backend/models.py`. Signup is `POST /api/signup`, login is `POST /api/login`, and `GET /api/me` accepts the bearer token returned by signup/login. Passwords are hashed before storage; the frontend keeps the short-lived token in local storage.

## Files

- `frontend/src/pages/Landing.jsx`, `Login.jsx`, `Signup.jsx`: landing and account forms.
- `frontend/src/lib/api.js`: API requests and browser session storage.
- `backend/main.py`: API startup, CORS, and health checks.
- `backend/models.py`, `database.py`: PostgreSQL user schema and connection/session setup.
- `backend/signup.py`, `login.py`, `security.py`: account creation, login, token validation, and password hashing.
- `database/create_users_table.sql`: equivalent manual table definition.
- `backend/requirements.txt`: Python packages.
