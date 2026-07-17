from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import List, Optional
from models.event import Event

class CreateEvent(SQLModel):
    title: str
    description: str
    location: str
    date_time: datetime
    capacity: int


class CreateResgisration(SQLModel):
    user_name: str
    user_email: str
    event_id: int


class UpdateEvent(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    date_time: Optional[datetime] = None
    capacity: Optional[int] = None


class UpdateResgisration(SQLModel):
    user_name: Optional[str] = None
    user_email: Optional[str] = None
    event_id: Optional[int] = None

class Login(SQLModel):
    email:str