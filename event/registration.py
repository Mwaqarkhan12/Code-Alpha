from sqlmodel import Session
from event.schema import CreateResgisration, UpdateResgisration
from models.registration import Registration
from sqlmodel import select
from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from auth.auth import create_token, decode_token
from config.config import get_session


auth_sch = OAuth2PasswordBearer(tokenUrl="event/login")

def register_for_event(register: CreateResgisration, session:Session):
    try:
        new_user = Registration(user_name=register.user_name, user_email=register.user_email, event_id=register.event_id)

        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        return new_user

    except Exception as e:
        raise str(e)



def update_registration(id:int, update_reg: UpdateResgisration, session: Session):
    try:
        current_reg = session.exec(select(Registration).where(Registration.id == id)).first()

        if not current_reg:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No registration found on this ID")
        
        update = update_reg.model_dump(exclude_unset=True)

        for k,v in update.items():
            setattr(current_reg,k,v)

        session.add(current_reg)
        session.commit()
        session.refresh(current_reg)

        return current_reg

    except Exception as e:
        raise str(e)
    

def cancel_reg(id:int, session:Session):
    try:
        cancelreg = session.exec(select(Registration).where(Registration.id == id)).first()

        if not cancelreg:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No registration exsist on thihs user ID")
        
        session.delete(cancelreg)
        session.commit()
        
        return {"message": "Registration canceled"}
        
    except Exception as e:
        raise str(e)
    


def login(email:str, session:Session):
    try:
        user = session.exec(select(Registration).where(Registration.user_email == email)).first()

        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incorrect email")
        
        token = create_token({"email":user.user_email})

        return token

    except Exception as e:
        raise e


def get_current_user(token:str = Depends(auth_sch), session:Session = Depends(get_session)):
    email = decode_token(token).get("email")
    
    user = session.exec(select(Registration).where(Registration.user_email == email)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not exsist")
    return user
    


def get_user(user:Registration):
    return {
        "user_name": user.user_name,
        "user_email":user.user_email,
        "event":user.event,
        "event_id": user.id
    }
