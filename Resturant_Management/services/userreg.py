from fastapi import HTTPException, status, Depends
from ..models import User
from ..schemas import Usercreate, UserLogin
from sqlmodel import Session, select, or_
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from auth.auth import veriypassword, passwordHasher
from auth.auth import create_token, decode_token
from config.config import get_session

login_schem = OAuth2PasswordBearer(tokenUrl="user/login")


def user_create(user:Usercreate, session:Session):
    stataemnt = session.exec(select(User).where(or_(User.email == user.email, User.username == user.username))).first()

    if stataemnt:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This User already exsist")

    hashpassword = passwordHasher(user.password)

    new_user = User(username=user.username, email=user.email, password=hashpassword, role= user.role)

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user


def login(userlogin:UserLogin, session:Session):
    statement = session.exec(select(User).where(User.email == userlogin.email)).first()

    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="This User not exsist")
    

    if not veriypassword(userlogin.password, statement.password):
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="This User not exsist")

    print(statement.email)
    token = create_token({"sub": statement.email})

    return {
        "access_token": token,
        "token_type": "bearer"
    }



def get_admin(token : str = Depends(login_schem), session:Session = Depends(get_session)):
    user_decoded = decode_token(token).get("sub")


    statement = session.exec(select(User).where(User.email == user_decoded)).first()
    if statement.role != "admin":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Only admin can update and delete")
    
    return statement