from fastapi import FastAPI, Request, File, UploadFile, BackgroundTasks, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, JSONResponse
from starlette.websockets import WebSocket, WebSocketDisconnect
from dotenv import load_dotenv
import os

from .routers import users, items
from . import auth, deps

load_dotenv()

app = FastAPI(title="FastAPI VS Code Starter", version="1.0.0")

# --- CORS (allow frontends to call your API) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Static & Templates ---
app.mount("/static", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "static")), name="static")
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), "templates"))

# --- Routers ---
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])

# --- Custom error handling ---
class AppError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code

@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})

# --- Root routes ---
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "title": "FastAPI Starter"})

@app.get("/ping")
async def ping():
    return {"status": "ok"}

# --- File Upload example ---
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # For demo: we won't store the file; just echo metadata
    content = await file.read()
    return {"filename": file.filename, "content_type": file.content_type, "size": len(content)}

# --- Background tasks example ---
def fake_send_email(to: str, subject: str, body: str):
    # In real apps, integrate with an email service
    print(f"[BackgroundTask] Sending email to {to}: {subject}\n{body}")

@app.post("/send-email")
async def send_email(bg: BackgroundTasks, to: str, subject: str, body: str):
    bg.add_task(fake_send_email, to, subject, body)
    return {"message": "Email scheduled"}

# --- WebSocket example (echo) ---
@app.websocket("/ws/echo")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            data = await ws.receive_text()
            await ws.send_text(f"echo: {data}")
    except WebSocketDisconnect:
        pass

# --- Dependency example (pagination) ---
@app.get("/search")
def search(q: str, paging: deps.Paging = Depends(deps.get_paging)):
    # Dummy search result
    total = 42
    return {"query": q, "page": paging.page, "size": paging.size, "total": total}