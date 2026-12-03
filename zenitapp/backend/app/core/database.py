from sqlalchemy import Numeric, create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings

database_url = settings.DATABASE_URL
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)
connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}

engine = create_engine(database_url, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Montos de dinero: decimal exacto en la base. asdecimal=False devuelve float en
# Python para no cambiar la API ni los cálculos existentes.
Money = Numeric(12, 2, asdecimal=False)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
