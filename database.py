from sqlalchemy.orm import create_session,DeclarativeBase
from sqlalchemy import create_engine

DB_URL = 'sqlite:///./main.db'
engine = create_engine(DB_URL)
LocalSession = create_session(engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = LocalSession
    try:
        yield db
    finally:
        db.close()