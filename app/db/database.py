
from sqlmodel import SQLModel, create_engine, Session
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/githubdb")

engine = create_engine(DATABASE_URL)

def get_session():
    with Session(engine) as session:
        yield session
