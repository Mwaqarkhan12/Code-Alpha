from models.model import Register
from models.schemas import User
from sqlmodel import Session, select
from fastapi import Depends, status, HTTPException
from auth.auth import create_token, decode_token, passwordHasher, veriypassword
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from config.config import get_session

# auth_schema = OAuth2PasswordBearer(tokenUrl="user/login")

def user_register(user: User, session:Session):
    try:
        exsisting_user = session.exec(select(Register).where(Register.username == user.username)).first()

        if exsisting_user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="This user already already exsist")

        hashpassword = passwordHasher(user.password)

        newuser = Register(username=user.username, password=hashpassword)
        session.add(newuser)
        session.commit()
        session.refresh(newuser)
        return newuser

    except Exception as e:
        return e



def login(user: User, session:Session):
    try:
        statement = session.exec(select(Register).where(Register.username == user.username)).first()

        if not statement:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect credentials")
        
        passwordverify = veriypassword(user.password, statement.password)
        if not passwordverify:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect passowrd")

        token = create_token({"username": statement.username})

        return {
    "access_token": token,
    "token_type": "bearer"
    }

    except Exception as e:
        return e


def get_current_user(token:str = "Depends(auth_schema)", session: Session = Depends(get_session)):
    username = decode_token(token).get("username")
    
    print(username)

    statement = session.exec(select(Register).where(Register.username == username)).first()
    if not statement:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect User IID or password")
    print(statement)
    return statement


def get_me(currnet_user: Register):
    return {
        "username":currnet_user.username,
        "password":currnet_user.password
    }