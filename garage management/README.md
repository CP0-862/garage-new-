# Garage Management

Separate starter API project for **Garage Management**, currently containing the **Login Module** so you can view, run, and update the codebase in Antigravity IDE and expand it with future garage features.

## Files

- `garage_management.py` — FastAPI backend API with login, session check, logout, health check, and future module placeholders.
- `static/index.html` — Web login page connected to the API.
- `start.sh` — Startup script running the server on port `8001`.
- `requirements.txt` — Python dependencies.

## Links (When Running)

- **Login Page:** `http://localhost:8001`
- **API Docs (Swagger UI):** `http://localhost:8001/docs`

## Default Demo Credentials

- **Manager:** `admin` / `garage123`
- **Staff:** `mechanic` / `auto123`

## How to Run Manually

```bash
cd "/home/md-nafiz-abdullah-jk/garage management"
./start.sh
```

