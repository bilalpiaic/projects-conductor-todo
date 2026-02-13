from typing import Generator

from sqlmodel import Session, SQLModel, create_engine
import os

# Use an environment variable for the database URL for flexibility
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/test_todoapp")

engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session