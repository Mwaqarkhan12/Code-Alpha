from fastapi import APIRouter,  Depends
from .services import create_employer, update_employer, get_employer, delete_employer
from sqlmodel import Session
from config.config import get_session
from ..schemas import EmployerCreate, EmployerRead, EmployerUpdate

endpoint = APIRouter(prefix="/employer", tags=["EMPLOYER"])

@endpoint.post("/create")
def createEmployer(employer:EmployerCreate, session:Session = Depends(get_session)):
    result = create_employer(employer, session)
    return result


@endpoint.put("/update")
def updateEmploye(id:int, updateempler:EmployerUpdate, session:Session = Depends(get_session)):
    result = update_employer(id, updateempler, session)
    return result

@endpoint.delete("/delete")
def deleteemployee(id:int, session:Session = Depends(get_session)):
    result = delete_employer(id, session)
    return result


@endpoint.get("/view")
def view_employer(id:int, session:Session = Depends(get_session)):
    result = get_employer(id, session)
    return result