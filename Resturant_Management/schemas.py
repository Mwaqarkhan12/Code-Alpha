from sqlmodel import SQLModel
from typing import Optional
from datetime import datetime


class Usercreate(SQLModel):
    username:str
    email:str
    password:str
    role:str


class UserLogin(SQLModel):
    email:str
    password:str
    

class MenuItemcreate(SQLModel):
    name: str
    description: str
    price: float
    category: str
    available: bool

class MenuItemUpdate(SQLModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[str] = None
    category: Optional[str] = None
    available: Optional[bool] = None


class CreateReservation(SQLModel):
    customer_name: str
    phone: str
    reservation_time: datetime
    guests: int
    table_id: int
    status: str


class ReservationUpdate(SQLModel):
    customer_name: Optional[str] = None
    phone: Optional[str] = None
    reservation_time: Optional[datetime] = None
    guests: Optional[int] = None
    table_id: Optional[int] = None
    status: Optional[str] = None

class RestaurantTableCreate(SQLModel):
    table_number: int
    seats: int
    status: str

class RestaurantTableUpdate(SQLModel):
    table_number: Optional[int] = None
    seats: Optional[int] = None
    status: Optional[str] = None


class InventoryCreate(SQLModel):
    ingredient: str
    quantity: int
    unit: str
    minimum_stock: int


class InentortUpdate(SQLModel):
    ingredient : Optional[str] = None
    quantity : Optional[str] = None
    unit : Optional[str] = None
    minimum_stock : Optional[str] = None


class OrderCreate(SQLModel):
    table_id: int
    total_amount: float
    status: str
    created_at: datetime

class OrderUpdate(SQLModel):
    table_id: Optional[int] = None
    total_amount: Optional[float] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None


class OrderItemCreate(SQLModel):
    order_id: int
    menu_item_id: int
    quantity: int
    price: float

class OrderItemUpdate(SQLModel):
    order_id: Optional[int] = None
    menu_item_id: Optional[int] = None
    quantity: Optional[int] = None
    price: Optional[float] = None