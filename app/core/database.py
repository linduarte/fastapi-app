from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from .config import settings

# Engine síncrono (mais estável para início)
engine = create_engine(
    settings.DATABASE_URL.replace("+aiosqlite", ""),  # Remove driver assíncrono
    echo=settings.DEBUG,
    future=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """Dependency para injetar sessão de banco"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
