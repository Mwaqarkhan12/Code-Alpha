from fastapi import HTTPException, status
from sqlmodel import select, Session
from ..models import Job, Employer
from ..schemas import JobCreate, JobUpdate, JobSearch, JobRead


def create_job(job: JobCreate, session: Session):
    employer = session.get(Employer, job.employer_id)
    if not employer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employer not found.")
    
    db_job = Job.model_validate(job)
    
    session.add(db_job)
    session.commit()
    session.refresh(db_job)
    
    return db_job


def update_job(job_id: int, job_update: JobUpdate, session: Session):
    
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found.")
    
    job.sqlmodel_update(job_update.model_dump(exclude_unset=True))

    session.add(job)
    session.commit()
    session.refresh(job)
    return job


def delete_job(job_id: int, session: Session):
    job = session.get(Job, job_id)

    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found.")

    session.delete(job)
    session.commit()

    return {"message": "Job deleted sucessfully"}


def get_job(job_id: int, session: Session):
    job = session.get(Job, job_id)

    if not job:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found.")
    return job