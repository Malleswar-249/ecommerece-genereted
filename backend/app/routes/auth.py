from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.database import Session
from app.models import User
from app.utils import get_user, get_password_hash

auth_router = APIRouter()

@auth_router.post("/api/register")
def register(form_data: OAuth2PasswordRequestForm = Depends()):
    user = get_user(form_data.username)
    if user:
        raise HTTPException(status_code=400, detail="User already exists")
    hashed_password = get_password_hash(form_data.password)
    user = User(email=form_data.username, password=hashed_password, phone=form_data.phone)
    Session.add(user)
    Session.commit()
    return {"token": "token"}

@auth_router.post("/api/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = get_user(form_data.username)
    if not user or not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {"token": "token"}