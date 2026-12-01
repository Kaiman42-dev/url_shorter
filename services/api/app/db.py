import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.environ["DATABASE_URL"] # read the variable put in .env

engine = create_engine(DATABASE_URL) # create object who manages the connection to the database
SessionLocal = sessionmaker(bind=engine) # create a session factory that will be used to create sessions for interacting with the database


class Base(DeclarativeBase):
    pass

def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()