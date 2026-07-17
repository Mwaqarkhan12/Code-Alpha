from sqlmodel import SQLModel, Session, select, or_
from ..models import Candidate
from ..schemas import CandidateCreate, CandidateUpdate, CandidateRead
from fastapi import HTTPException, status



def create_candidate(candidate: CandidateCreate, session: Session):
    existing = session.exec(select(Candidate).where(Candidate.email == candidate.email)).first()

    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists.")

    db_candidate = Candidate.model_validate(candidate)

    session.add(db_candidate)
    session.commit()
    session.refresh(db_candidate)

    return db_candidate


def update_candidate(candidate_id: int, candidate_update: CandidateUpdate, session: Session):
    candidate = session.get(Candidate, candidate_id)

    if not candidate:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found.")

    if candidate_update.email:
        existing = session.exec(select(Candidate).where(Candidate.email == candidate_update.email,
            Candidate.id != candidate_id)).first()

        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already exists.",
            )

    candidate.sqlmodel_update(candidate_update.model_dump(exclude_unset=True))

    session.add(candidate)
    session.commit()
    session.refresh(candidate)

    return candidate


def delete_candidate(candidate_id: int, session: Session):
    candidate = session.get(Candidate, candidate_id)

    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found.")

    session.delete(candidate)
    session.commit()

    return {"message": "Candidate deleted sucessfully"}


def get_candidate(candidate_id: int, session: Session):
    candidate = session.get(Candidate, candidate_id)

    if not candidate:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Candidate not found.",
        )

    return candidate