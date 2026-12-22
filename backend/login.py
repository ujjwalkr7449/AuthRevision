from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import APIRouter

router = APIRouter()


class loginRequest(BaseModel):
    email:str
    password:str


