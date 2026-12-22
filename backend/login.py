from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter()


class loginRequest(BaseModel):
    email:str
    password:str
    

@router.post("/login")
def login(login:loginRequest):
    print(f"User with email {login.email} logged in successfully!")
    return {"message":f"User with email {login.email} logged in successfully!"}
