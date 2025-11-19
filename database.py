#import contextlib

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./myapi.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,connect_args={"check_same_thread":False}
)
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()

# with문을 벗어나는 순간 db.close()
#@contextlib.contextmanager FastAPI 종속성 주입의 동작을 위해 제거
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()