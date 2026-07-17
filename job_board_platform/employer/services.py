from fastapi import HTTPException, status
from sqlmodel import Session, select, or_
from ..models import Employer
from ..schemas import EmployerCreate, EmployerRead, EmployerUpdate




def create_employer(employer: EmployerCreate, session: Session):
    existing = session.exec(select(Employer).where(or_(Employer.company_name == employer.company_name,Employer.email == employer.email,Employer.phone == employer.phone if employer.phone else False,Employer.website == employer.website if employer.website else False,))
    ).first()

    if existing:
        fields = {
            "Company name": existing.company_name == employer.company_name,
            "Email": existing.email == employer.email,
            "Phone number": employer.phone and existing.phone == employer.phone,
            "Website": employer.website and existing.website == employer.website,
        }

        field = next(name for name, matched in fields.items() if matched)
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"{field} already exists.",
        )

    db_employer = Employer.model_validate(employer)
    session.add(db_employer)
    session.commit()
    session.refresh(db_employer)

    return db_employer


def update_employer(employer_id: int, employer_update: EmployerCreate, session: Session):
    employer = session.get(Employer, employer_id)

    if not employer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employer not found.",
        )

    existing = session.exec(
        select(Employer).where(
            Employer.id != employer_id,
            or_(
                Employer.company_name == employer_update.company_name,
                Employer.email == employer_update.email,
                Employer.phone == employer_update.phone if employer_update.phone else False,
                Employer.website == employer_update.website if employer_update.website else False,
            ),
        )
    ).first()

    if existing:
        fields = {
            "Company name": existing.company_name == employer_update.company_name,
            "Email": existing.email == employer_update.email,
            "Phone number": employer_update.phone
            and existing.phone == employer_update.phone,
            "Website": employer_update.website
            and existing.website == employer_update.website,
        }

        field = next(name for name, matched in fields.items() if matched)

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"{field} already exists.",
        )

    employer.sqlmodel_update(employer_update.model_dump())

    session.add(employer)
    session.commit()
    session.refresh(employer)
    return employer


def delete_employer(employer_id: int, session: Session):
    employer = session.get(Employer, employer_id)

    if not employer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employer not found.")

    session.delete(employer)
    session.commit()
    return {"message": "Employer deleted sucessfully"}


def get_employer(employer_id: int, session: Session):
    employer = session.get(Employer, employer_id)

    if not employer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employer not found.",
        )

    return employer