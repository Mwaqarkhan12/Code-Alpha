from dotenv import load_dotenv
from sqlmodel import create_engine, Session, SQLModel
import os

load_dotenv()

DATABASE_URL = os.getenv("POSGRESSQL")

engine = create_engine(DATABASE_URL)


def get_session():
    with Session(engine) as session:
        yield session


