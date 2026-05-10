import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.db.database import Base
from src.db.models import Property

# Use in-memory SQLite for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

@pytest.fixture(scope="module")
def db_session():
    engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

def test_create_property(db_session):
    new_property = Property(
        address="123 Test St",
        listing_price=300000,
        days_on_market=40,
        property_type="House",
        square_footage=1600,
        property_history="N/A"
    )
    db_session.add(new_property)
    db_session.commit()
    
    db_property = db_session.query(Property).filter(Property.address == "123 Test St").first()
    assert db_property is not None
    assert db_property.listing_price == 300000
    assert db_property.days_on_market == 40

def test_unique_address_constraint(db_session):
    # Try to add a property with the same address
    p1 = Property(address="456 Unique St", listing_price=100)
    p2 = Property(address="456 Unique St", listing_price=200)
    db_session.add(p1)
    db_session.commit()
    
    db_session.add(p2)
    with pytest.raises(Exception): # SQLAlchemy or DB specific error
        db_session.commit()
    db_session.rollback()
