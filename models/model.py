from sqlmodel import SQLModel, Field


class URL(SQLModel, table=True):
    id:int = Field(default=None, primary_key=True)
    original_url: str
    short_url:str


class Register(SQLModel, table=True):
    id:int = Field(default=None, primary_key=True)
    username:str
    password:str

