from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..services.reservation import cancel_reservation, create_reservation
from ..schemas import CreateReservation
from config.config import get_session


router = APIRouter(prefix="/reserv", tags=['RESERVATIONS'])

@router.post("/create")
def reservation(createreservation: CreateReservation, session:Session = Depends(get_session)):
    result = create_reservation(createreservation,session)
    return result

@router.delete("/cancel")
def reserv_cancel(id:int, session:Session = Depends(get_session)):
    result = cancel_reservation(id, session)
    return result

