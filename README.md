# FastAPI VS Code Starter (Beginner Friendly)

This project shows a **kitchen‑sink** FastAPI app with: CRUD, validation (Pydantic), query/path params,
file upload, authentication (JWT), dependencies, background tasks, WebSocket, templates/static,
error handling, CORS, and tests.

## Quickstart

```bash
# 1) Create & activate a virtual environment (macOS/Linux)
python3 -m venv .venv
source .venv/bin/activate

# 1) (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Install deps
pip install -r requirements.txt

# 3) Set env vars (copy .env.example to .env and edit if needed)
cp .env.example .env  # or copy manually on Windows

# 4) Run the server (reload for dev)
uvicorn app.main:app --reload

# Open:
# http://127.0.0.1:8000
# http://127.0.0.1:8000/docs
```

## Run tests
```bash
pytest -q
```