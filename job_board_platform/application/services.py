from fastapi import HTTPException, status
from sqlmodel import select, Session
from ..models import Application
from ..schemas import ApplicationCreate, ApplicationRead, ApplicationUpdate


def create_application(session: Session, application: ApplicationCreate):
    try:
        db_application = Application.model_validate(application)

        session.add(db_application)
        session.commit()
        session.refresh(db_application)

        return db_application
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid job_id, candidate_id, or resume_id.")


def get_application(session: Session, application_id: int):
    try:
        application = session.get(Application, application_id)

        if not application:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found.")

        return application

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Database error: {str(e)}")


def get_applications(session: Session, skip: int = 0, limit: int = 100):
    try:
        statement = select(Application).offset(skip).limit(limit)
        return session.exec(statement).all()

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Database error: {str(e)}")
    

def update_application(session: Session, application_id: int, application: ApplicationUpdate):
    try:
        db_application = session.get(Application, application_id)

        if not db_application:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found.")

        update_data = application.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_application, key, value)

        session.add(db_application)
        session.commit()
        session.refresh(db_application)

        return db_application

    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid data provided.")

def delete_application(session: Session, application_id: int):
    try:
        db_application = session.get(Application, application_id)

        if not db_application:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Application not found.",
            )

        session.delete(db_application)
        session.commit()

        return {
            "message": "Application deleted successfully."
        }

    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Database error: {str(e)}")
    
