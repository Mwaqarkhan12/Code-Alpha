from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..models import Application
from config.config import get_session
from ..schemas import ApplicationCreate, ApplicationRead, ApplicationUpdate
from .services import create_application, update_application, get_application, get_applications, delete_application


router = APIRouter(prefix="/application", tags=["Applications"])

@router.post("/create")
def createApplication(applicatiocreate: ApplicationCreate, session: Session = Depends(get_session)):
    result = create_application(session,applicatiocreate)
    return result

@router.put("/update")
def updateApplication(id:int, updateapplication:ApplicationUpdate, session:Session = Depends (get_session)):
    result =  update_application(session, id, updateapplication)
    return result

@router.get("/{id}")
def getApplication(id:int, session:Session = Depends(get_session)):
    resuult = get_application(session, id)

@router.get("/allapplications")
def getApplications(skip:int, limit: int, session: Session = Depends(get_session)):
    result = get_applications(session, skip, limit)
    return result

@router.delete("/delete")
def deleteApplication(id:int, session:Session = Depends(get_session)):
    result = delete_application(session, id)
    return result