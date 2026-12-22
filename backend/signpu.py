from fastapi import FastAPI , APIRouter
from pydantic import BaseModel, Emailstr

router = APIRouter()
#define structure of the data that will be coming from the frontend
class SignupRequest(BaseModel):
    name:str
    email:Emailstr
    password:str
    
#signup API endpoint
