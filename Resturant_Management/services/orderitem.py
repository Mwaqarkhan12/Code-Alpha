from fastapi import HTTPException, status
from sqlmodel import Session, select
from ..schemas import OrderItemCreate, OrderItemUpdate
from ..models import OrderItem

def create_order_item(orderitem: OrderItemCreate, session:Session):
    order = OrderItem(order_id=orderitem.order_id, menu_item_id=orderitem.menu_item_id, quantity=orderitem.quantity, price=orderitem.price)

    session.add(order)
    session.commit()
    session.refresh(order)
    return order


def update_order(id:int, update_order: OrderItemUpdate, session : Session):
    statement = session.exec(select(OrderItem).where(OrderItem.id == id)).first()

    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No Order Item Exsist")
    
    update_item = update_order.model_dump(exclude_unset=True)

    for k, v in update_item.items():
        setattr(statement, k,v)

    session.add(statement)
    session.commit()
    session.refresh(statement)

    return statement


def cancel_order_item(id:int, session:Session):
    statement = session.exec(select(OrderItem).where(OrderItem.id == id)).first()

    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No order found")

    session.delete(statement)
    session.commit()

    return {"message": "Order Item canceled"}