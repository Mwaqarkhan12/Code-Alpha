from fastapi import HTTPException, status, Depends
from sqlmodel import Session, select
from ..models import RestaurantTable
from ..schemas import RestaurantTableCreate, RestaurantTableUpdate

def table_create(table : RestaurantTableCreate, session:Session):
    exsisting_table = session.exec(select(RestaurantTable).where(RestaurantTable.table_number == table.table_number)).first()

    if exsisting_table:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="This table number already exsist")
    
    add_table = RestaurantTable(table_number=table.table_number, seats=table.seats, status=table.status)

    session.add(add_table)
    session.commit()
    session.refresh(add_table)

    return add_table

def update_table(id: int, updatetable: RestaurantTableUpdate, session:Session):

    statement = session.exec(select(RestaurantTable).where(RestaurantTable.id == id)).first()
    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="This table number already exsist")
    
    update = updatetable.model_dump(exclude_unset=True)

    for k, v in update.items():
        setattr(statement,k,v)

    session.add(statement)
    session.commit()
    session.refresh(statement)

    return statement


def delete_table(id:int, session:Session):
    statement = session.exec(select(RestaurantTable).where(RestaurantTable.id == id)).first()
    if not statement:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No Table found on this ID")

    session.delete(statement)
    session.commit()

    return {"Message": "Table deleted"}


def get_table(session:Session, available_tables: str|None = None,  id:int |None = None):
    table = session.exec(select(RestaurantTable).where(RestaurantTable.id == id)).first()

    if table:
        return table
    
    available_tables = session.exec(select(RestaurantTable).where(RestaurantTable.status == available_tables)).all()
    
    return available_tables

