import os
from typing import Annotated

from dotenv import load_dotenv
from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy import create_engine


load_dotenv()
engine = create_engine(os.environ['DATABASE_URL'])

def get_db():
    with Session(engine) as session:
        yield session

DB = Annotated[Session, Depends(get_db)]