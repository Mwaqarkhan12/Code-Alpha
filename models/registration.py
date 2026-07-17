from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime



class Registration(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_name: str = Field(index=True)
    user_email: str
    registration_date: datetime = Field(default_factory=datetime.utcnow)
    event_id: int = Field(foreign_key="event.id")
    event: Optional["Event"] = Relationship(back_populates="registrations")