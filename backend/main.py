from fastapi import FastAPI ,Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import get_db

from fastapi.middleware.cors import CORSMiddleware
from signup import router as signup_router
from login import router as login_router
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(signup_router, prefix="/api")
app.include_router(login_router, prefix="/api")

@app.get("/")
def home():
    return {"message": "Hello World"}

# Test PostgreSQL connection
@app.get("/db-check")
def check_database(db: Session = Depends(get_db)):
# Test PostgreSQL connection
@app.get("/db-check")
def check_database(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "message": "PostgreSQL connected successfully!"
    }