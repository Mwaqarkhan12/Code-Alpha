from fastapi import APIRouter, Depends
from config.config import get_session
from models.model import Register
from models.schemas import User
from sqlmodel import SQLModel, Session
from ragister.register import user_register, login, get_current_user, get_me
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/user", tags=["users registers"])


@router.post("/register")
def createUser(user: User, session:Session = Depends(get_session)):
    result = user_register(user, session)
    return result


@router.post("/login")
def loginuser(user:OAuth2PasswordRequestForm = Depends(), session:Session = Depends(get_session)):
    user_pass = User(username=user.username, password=user.password)
    result = login(user_pass, session)    
    return result


@router.get("/current")
def current_user(currentuser: User = Depends(get_current_user)):
    result = get_me(currentuser)
    return result