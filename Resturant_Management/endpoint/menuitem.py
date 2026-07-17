from fastapi import APIRouter, Depends
from ..services.menuitem import create_menu_item, update_item, delete_item, get_menu
from ..schemas import MenuItemcreate, MenuItemUpdate
from sqlmodel import Session
from config.config import get_session
from typing import Optional

router = APIRouter(prefix="/menu", tags=["Menu Items"])

@router.post("/create")
def create_menu(item:MenuItemcreate, session:Session = Depends(get_session)):
    result = create_menu_item(item, session)
    return result


@router.put("/update")
def update_items(id:int, updateitem:MenuItemUpdate, session:Session = Depends(get_session)):
    result = update_item(id, updateitem, session)
    return result


@router.delete("/delete")
def item_delete(id:int, session:Session = Depends(get_session)):
    result = delete_item(id, session)
    return result


@router.get("/items")
def get_menu_item(category: str | None = None, available:bool | None = True, session:Session = Depends(get_session)):
    return get_menu(session, category, available)