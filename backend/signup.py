from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session

from database import get_db
from models import User
from security import create_access_token, hash_password

router = APIRouter()


class SignupRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)


@router.post("/signup", status_code=status.HTTP_201_CREATED)

def signup(user: SignupRequest, db: Session = Depends(get_db)):
    email = user.email.lower()
    
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=409, detail="An account with this email already exists.")
    account = User(name=user.name.strip(), email=email, password_hash=hash_password(user.password))
    db.add(account)
    db.commit()
    db.refresh(account)
    return {
        "access_token": create_access_token(account.id),
        "token_type": "bearer",
        "user": {"id": account.id, "name": account.name, "email": account.email},
    }
