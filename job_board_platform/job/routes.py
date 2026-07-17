from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..models import Job
from .services import create_job, update_job, delete_job, get_job
from ..schemas import JobCreate, JobRead, JobSearch, JobUpdate
from config.config import get_session

router = APIRouter(prefix="/job", tags=["Jobs"])

@router.post("/create")
def createJob(job:JobCreate, session:Session =Depends(get_session)):
    result = create_job(job, session)
    return result

@router.put("/update")
def jobUpdate(id:int, updatejob:JobUpdate, session:Session = Depends(get_session)):
    result = update_job(id, updatejob, session)
    return result

@router.delete("/delete")
def deleteJob(id:int, session:Session = Depends(get_session)):
    result = delete_job(id, session)
    return result

@router.get("/get")
def getJob(id:int, session:Session = Depends(get_session)):
    result = get_job(id, session)
    return result

