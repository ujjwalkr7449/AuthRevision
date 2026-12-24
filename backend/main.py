import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
from login import router as login_router
from signup import router as signup_router
import models  

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AuthApp API")
origins = [origin.strip() for origin in os.getenv("FRONTEND_ORIGINS", "http://localhost:5173").split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(signup_router, prefix="/api")
app.include_router(login_router, prefix="/api")


@app.get("/")
def home():
    return {"message": "AuthApp API is running"}


@app.get("/db-check")
def check_database():
    from sqlalchemy import text

    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"message": "PostgreSQL connected successfully"}
