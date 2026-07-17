from fastapi import APIRouter, Depends
from event.event import create_event, update_event, delete_event
from sqlmodel import SQLModel, Session
from event.schema import CreateEvent, CreateResgisration, UpdateEvent, UpdateResgisration
from config.config import get_session
from event.registration import register_for_event, update_registration, cancel_reg, login,get_current_user, get_user
from models.registration import Registration
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/event", tags=["EVENTS"])


@router.post("/")
def createevent(event:CreateEvent, session:Session = Depends(get_session)):
    result = create_event(event, session)
    return result

@router.post("/register")
def register_event(reg_event:CreateResgisration, session: Session = Depends(get_session)):
    result = register_for_event(reg_event, session)
    return result

@router.put("/update/{id}")
def event_update(id:int, event: UpdateEvent, session:Session = Depends(get_session)):
    result = update_event(id, event, session)
    return result


@router.delete("/delete/{id}")
def event_delete(id:int, session:Session = Depends(get_session)):
    result = delete_event(id, session)
    return result

@router.put("/reg/{id}")
def update_reg(id:int, update: UpdateResgisration, session:Session = Depends(get_session)):
    result = update_registration(id, update, session)
    return result

@router.delete("/delete/reg/{id}")
def delete_reg(id:int, session:Session = Depends(get_session)):
    result = cancel_reg(id, session)
    return result

@router.post("/login")
def user_login(email:OAuth2PasswordRequestForm = Depends(), session:Session = Depends(get_session)):
    result = login(email.username, session)
    return {
    "access_token": result,
    "token_type": "bearer"
}

@router.get("/user")    
def get_user_detail(user: Registration = Depends(get_current_user)):
    result = get_user(user)
    return result