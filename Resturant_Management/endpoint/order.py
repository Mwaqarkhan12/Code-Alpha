from fastapi import Depends, APIRouter
from sqlmodel import Session
from config.config import get_session
from ..schemas import OrderCreate, OrderUpdate
from ..services.order import create_order, update_order, view_order

endpoint = APIRouter(prefix="/order", tags=["ORDERS"])

@endpoint.post("/create")
def order_create(ordercreate:OrderCreate, session:Session = Depends(get_session)):
    result = create_order(ordercreate, session)
    return result


@endpoint.put("/update")
def order_update(id:int, update:OrderUpdate, session:Session = Depends(get_session)):
    result = update_order(id< update, session)
    return result

@endpoint.get("/view")
def orderView(id:int, session:Session = Depends(get_session)):
    result = view_order(id, session)
    return result

