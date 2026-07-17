from fastapi import HTTPException, status
from sqlmodel import Session, select
from ..schemas import OrderCreate, OrderUpdate
from ..models import Order


def create_order(order:OrderCreate, session:Session):
    new_order = Order(table_id=order.table_id, total_amount=order.total_amount, status=order.status, created_at=order.created_at)

    session.add(new_order)
    session.commit()
    session.refresh(new_order)

    return new_order

def update_order(id:int, updateorder:OrderUpdate, session:Session):
    statement = session.exec(select(Order).where(Order.id == id)).first()

    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No order exsist")

    update_order = updateorder.model_dump(exclude_unset=True)

    for k,v in update_order.items():
        setattr(statement, k, v)

    session.add(statement)
    session.commit()
    session.refresh(statement)

    return statement

def delete_order(id:int, session:Session):
    statment = session.exec(select(Order).where(Order.id == id)).first()

    if not statment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not exsist")
    
    session.delete(statment)
    session.commit()

    return {"message": "Your order deleted sucessfully"}

def view_order(id:int, session:Session):
    statment = session.exec(select(Order).where(Order.id == id)).first()

    if not statment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No order exsist on this ID")
    
    return statment