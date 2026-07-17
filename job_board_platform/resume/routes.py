from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..models import Resume
from ..schemas import ResumeCreate, ResumeRead, ResumeUpdate
from config.config import get_session
from .services import create_resume, update_resume, get_resume, delete_resume

router = APIRouter(prefix="/resume", tags=["Resumes"])

@router.post("/create")
def creteResume(resume: ResumeCreate, session:Session = Depends(get_session)):
    result = create_resume(resume, session)
    return result

@router.put("/update")
def resumeUpdate(id:int, updateresume:ResumeUpdate, session:Session = Depends(get_session)):
    result = update_resume(id, updateresume, session)
    return result


@router.delete("/delete")
def resume_delete(id:int, session:Session = Depends(get_session)):
    result = delete_resume(id, session)
    return result


@router.get("/view")
def view_resume(id: int, session:Session = Depends(get_session)):
    result = get_resume(id, session)
    return result
