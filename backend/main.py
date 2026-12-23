from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from signup import router as signup_router
from login import router as login_router
from database import Base, engine as database_engine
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
app.include_router(database_engine, prefix="/api")

@app.get("/")
def home():
    return {"message": "Hello World"}