from fastapi import HTTPException, status
from sqlmodel import select, Session
from ..models import Resume, Candidate
from ..schemas import ResumeCreate, ResumeRead, ResumeUpdate
from config.config import get_session


def create_resume(resume: ResumeCreate, session: Session):
    candidate = session.get(Candidate, resume.candidate_id)

    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found.")

    db_resume = Resume.model_validate(resume)

    session.add(db_resume)
    session.commit()
    session.refresh(db_resume)

    return db_resume


def get_resume(resume_id: int, session: Session):
    resume = session.get(Resume, resume_id)

    if not resume:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")

    return resume


def update_resume(resume_id: int, resume_update: ResumeUpdate, session: Session):
    resume = session.get(Resume, resume_id)

    if not resume:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")

    resume.sqlmodel_update(resume_update.model_dump(exclude_unset=True))

    session.add(resume)
    session.commit()
    session.refresh(resume)

    return resume


def delete_resume(resume_id: int, session: Session):
    resume = session.get(Resume, resume_id)

    if not resume:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")

    session.delete(resume)
    session.commit()

    return {"message": "Resume Deleyed sucessfully"}