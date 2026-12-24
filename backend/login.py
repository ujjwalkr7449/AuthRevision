from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session

from database import get_db
from models import User
from security import create_access_token, decode_access_token, verify_password

router = APIRouter()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=72)


def current_user(authorization: str | None = Header(default=None), db: Session = Depends(get_db)):
    
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Please log in to continue.")
    
    user_id = decode_access_token(authorization[7:])
    
    user = db.query(User).filter(User.id == user_id).first() if user_id else None
    
    if not user:
        raise HTTPException(status_code=401, detail="Your session is invalid or expired. Please log in again.")
    return user


@router.post("/login")

def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == credentials.email.lower()).first()
    
    
    if not user or not verify_password(credentials.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Email or password is incorrect.")
    
    return {
        "access_token": create_access_token(user.id),
        "token_type": "bearer",
        "user": {"id": user.id, "name": user.name, "email": user.email},
    }


@router.get("/me")


def me(user: User = Depends(current_user)):
    return {"id": user.id, "name": user.name, "email": user.email}

