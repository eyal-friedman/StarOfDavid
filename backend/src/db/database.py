from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from src.core.config import settings

# Use DATABASE_URL from settings
# For local testing, you might want to use sqlite or a local postgres
# For now, we'll assume settings.DATABASE_URL is configured
engine = create_engine(settings.DATABASE_URL if settings.DATABASE_URL else "sqlite:///./test.db")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
