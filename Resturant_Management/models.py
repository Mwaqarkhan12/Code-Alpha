from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List


class MenuItem(SQLModel, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str
    price: float
    category: str
    available: bool
    order: List["OrderItem"] = Relationship(back_populates="menu")

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str
    email: str = Field(unique=True, index=True)
    password: str
    role: str


class RestaurantTable(SQLModel, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)
    table_number: int
    seats: int
    status: str
    reservation:List['Reservation'] = Relationship(back_populates="table", sa_relationship_kwargs={"cascade": "all, delete-orphan"})
    
    orders: List["Order"] = Relationship(back_populates="table", sa_relationship_kwargs={"cascade": "all, delete-orphan"})


class Inventory(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    ingredient: str
    quantity: int
    unit: str
    minimum_stock: int


class Reservation(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_name: str
    phone: str
    reservation_time: datetime
    guests: int
    table_id: int = Field(foreign_key="restauranttable.id")
    status: str
    table: Optional["RestaurantTable"] = Relationship(back_populates="reservation")

class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    table_id:int = Field(foreign_key="restauranttable.id")
    total_amount: float
    status: str
    created_at: datetime
    table: Optional["RestaurantTable"] = Relationship(back_populates="orders")
    
    order_item: List["OrderItem"] = Relationship(back_populates="order", sa_relationship_kwargs={"cascade": "all, delete-orphan"})


class OrderItem(SQLModel, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)
    order_id: int = Field(foreign_key="order.id")
    menu_item_id:int = Field(foreign_key="menuitem.id")
    quantity: int
    price: float
    menu: Optional["MenuItem"] = Relationship(back_populates="order")
    order: Optional["Order"] = Relationship(back_populates="order_item")