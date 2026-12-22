from fastapi import FastAPI , APIRouter
from pydantic import BaseModel, EmailStr

router = APIRouter()
#define structure of the data that will be coming from the frontend
class SignupRequest(BaseModel):
    name:str
    email:EmailStr
    password:str
    
#signup API endpoint
@router.post("/singup")
def signup(user:SignupRequest):
    print(f"User {user.name} with email {user.email} signed up successfully!")
    return {"message":f"User {user.name} with email {user.email} signed up successfully!"}
