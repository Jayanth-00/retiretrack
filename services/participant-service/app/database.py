"""
This is the one file that knows how to talk to Postgres. Everything
else asks for a session through get_db() rather than importing the
engine directly — that's what lets us swap the connection details
per environment without touching business logic.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import settings

engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Every SQLAlchemy model inherits from this so Alembic can find them all
# in one place when generating migrations.
Base = declarative_base()


def get_db():
    """FastAPI dependency: hands each request its own DB session,
    and guarantees it gets closed even if the request raises."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
