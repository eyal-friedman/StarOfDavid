from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from src.db.database import Base

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    address = Column(String, index=True, unique=True)
    listing_price = Column(Integer)
    days_on_market = Column(Integer)
    property_type = Column(String)
    square_footage = Column(Integer)
    property_history = Column(String) # Simplified for now
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
