from fastapi import FastAPI, Depends
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from pathlib import Path
from . import models, schemas, database

# Setup
app = FastAPI(title="CodeShelf API")
models.Base.metadata.create_all(bind=database.engine)
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

# Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Home page
@app.get("/", include_in_schema=False)
def serve_home():
    return FileResponse(FRONTEND_DIR / "index.html")

# Cheatsheets page
@app.get("/cheatsheets", include_in_schema=False)
def serve_cheatsheets():
    return FileResponse(FRONTEND_DIR / "cheatsheets.html")

# Editor page
@app.get("/editor", include_in_schema=False)
def serve_editor():
    return FileResponse(FRONTEND_DIR / "editor.html")

# --- API Endpoints ---

@app.post("/tasks/", response_model=schemas.TaskResponse)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    db_task = models.Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.get("/tasks/", response_model=list[schemas.TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).all()

@app.post("/messages/", response_model=schemas.MessageResponse)
def send_message(message: schemas.MessageCreate, db: Session = Depends(get_db)):
    db_message = models.Message(**message.dict())
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

@app.get("/messages/", response_model=list[schemas.MessageResponse])
def get_messages(db: Session = Depends(get_db)):
    return db.query(models.Message).all()
