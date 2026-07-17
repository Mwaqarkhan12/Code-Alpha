from sqlmodel import SQLModel


class Urlshorter(SQLModel):
    original_url:str


class User(SQLModel):
    username:str
    password:str
