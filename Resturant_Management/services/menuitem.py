from fastapi import FastAPI, APIRouter, status, HTTPException
from sqlmodel import SQLModel, select, Session
from typing import Optional, List
from ..models import *
from ..schemas import MenuItemcreate, MenuItemUpdate, ReservationUpdate, CreateReservation


def get_menu(session:Session, category:Optional[str] = None, available:bool = True):
    statement = session.exec(select(MenuItem).where(MenuItem.category == category)).all()
    if category:
        return statement
    available_menu = session.exec(select(MenuItem).where(MenuItem.available == available)).all()

    return available_menu


def create_menu_item(items:MenuItemcreate, session:Session):
    try:
        new_item = MenuItem(name=items.name, description=items.description, price=items.price, category=items.category, available=items.available)
        session.add(new_item)
        session.commit()
        session.refresh(new_item)
        return new_item
    
    except Exception as e:
        raise e
    

def update_item(id:int, update: MenuItemUpdate, session:Session):
    try:
        item = session.exec(select(MenuItem).where(MenuItem.id == id)).first()

        updateItem = update.model_dump(exclude_unset=True)

        for k,v in updateItem.items():
            setattr(item, k, v)
        session.add(item)
        session.commit()
        session.refresh(item)

        return item
    except Exception as e:
        raise e
    

def delete_item(menu_id:int, session:Session):
    item = session.exec(select(MenuItem).where(MenuItem.id == menu_id)).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="NO ITem Exssist on this id")
    
    session.delete(item)
    session.commit()
    return {"message": "Menu deleted Sucessfully"}