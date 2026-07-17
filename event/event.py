from event.schema import CreateEvent, UpdateEvent
from models.event import Event
from models.registration import Registration
from sqlmodel import Session, select
from fastapi import HTTPException, status

def create_event(event: CreateEvent, session:Session):
    try:
        newevent = Event(title=event.title, description=event.description, location=event.location, date_time=event.date_time, capacity=event.capacity)
        
        print(newevent)

        session.add(newevent)
        session.commit()
        session.refresh(newevent)
        return newevent

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="INTERNAL_SERVER_ERROR")
    

def update_event(id:int, update_eve:UpdateEvent, session:Session):
    try:

        event = session.exec(select(Event).where(Event.id == id)).first()

        if not event:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No event exsist on this user ID")

        update = update_eve.model_dump(exclude_unset=True)

        for k,v in update.items():
            setattr(event, k,v)

        session.add(event)
        session.commit()
        session.refresh(event)

        return event

    except Exception as e:
        return str(e)
    

def delete_event(id:int, session:Session):
    try:

        event = session.exec(select(Event).where(Event.id == id)).first()

        if not event:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No event exsist on this user ID")


        session.delete(event)
        session.commit()

        return {"message": "Event cancel"}

    except Exception as e:
        return str(e)