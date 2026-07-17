from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime



class Event(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    description: str
    location: str
    date_time: datetime
    capacity: int
    registrations: List["Registration"] = Relationship(back_populates="event")