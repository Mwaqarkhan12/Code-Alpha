from fastapi import APIRouter, Depends
from sqlmodel import Session
from config.config import get_session
from ..models import User
from ..schemas import Usercreate, UserLogin
from ..services.userreg import create_token, login, user_create, get_admin
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(prefix="/user", tags=["Users"])

@router.post("/reg")
def userReg(user:Usercreate, session:Session = Depends(get_session)):
    result = user_create(user, session)
    return result

@router.post("/login")
def userlogin(userlogin:OAuth2PasswordRequestForm = Depends(), session:Session = Depends(get_session)):
    user = UserLogin(email=userlogin.username, password=userlogin.password)
    result = login(user,session)
    print(result)
    return result

@router.get("/me")
def admin(is_admin:User = Depends(get_admin)):
    return is_admin