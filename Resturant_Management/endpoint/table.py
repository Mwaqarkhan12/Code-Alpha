from fastapi import APIRouter, Depends
from config.config import get_session
from ..schemas import RestaurantTableCreate, RestaurantTableUpdate
from ..services.table import table_create, update_table, delete_table, get_table
from ..services.userreg import get_admin
from sqlmodel import Session
from ..models import User

router = APIRouter(prefix="/table", tags=["TABLES"], dependencies=[Depends(get_admin)])

@router.post("/insert")
def create_table(table:RestaurantTableCreate, session: Session = Depends(get_session)):
    result = table_create(table, session)
    return result

@router.put("/update")
def table_update(id:int, update:RestaurantTableUpdate, session: Session = Depends(get_admin)):
    result = update_table(id, update, session)
    return result

@router.delete("/delete")
def table_delete(id:int, session:Session = Depends(get_session)):
    result = delete_table(id, session)
    return result


@router.get("/status")
def get_table_status(id: int | None = None, available_table: str | None = "Vacant", session:Session = Depends(get_session)):
    result = get_table(session, available_table, id)
    return result