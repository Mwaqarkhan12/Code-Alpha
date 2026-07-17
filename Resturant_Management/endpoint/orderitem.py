from fastapi import APIRouter, Depends
from sqlmodel import Session
from ..schemas import OrderItemCreate, OrderItemUpdate
from ..services.orderitem import cancel_order_item, create_order_item, update_order
from config.config import get_session

router = APIRouter(prefix="/orderitem", tags=["Order Items"])

@router.post("/")
def create_order(createItem: OrderItemCreate, session: Session = Depends(get_session)):
    result = create_order_item(createItem, session)
    return result

@router.put("/updateitem")
def update_item(updateitem:OrderItemUpdate, session: Session = Depends(get_session)):
    result = update_order(updateitem, session)
    return result

@router.delete('/delete')
def delete_order_item(id:int, session:Session = Depends(get_session)):
    result = cancel_order_item(id, session)
    return result

