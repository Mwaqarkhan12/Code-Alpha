from fastapi import status, HTTPException
from sqlmodel import Session, select
from ..models import Reservation, RestaurantTable
from ..schemas import CreateReservation



def create_reservation(resv:CreateReservation, session:Session):
    statement = session.get(RestaurantTable, resv.table_id)

    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Table not exsist")
        
    if statement.status == "reserved":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Table is already reserve")


    new_resv = Reservation(customer_name=resv.customer_name, phone=resv.phone, reservation_time=resv.reservation_time, guests=resv.guests, table_id=resv.table_id, status=resv.status)

    session.add(new_resv)
    session.commit()
    session.refresh(new_resv)
    return new_resv

def cancel_reservation(id:int, session:Session):
    statement = session.exec(select(Reservation).where(Reservation.id == id)).first()

    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No reservation found")
    
    session.delete(statement)
    session.commit()

    return {"message": "Reservation canceled"}




