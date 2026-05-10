from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "StarOfDavid API is running"}

def test_get_daily_report():
    response = client.get("/report/daily")
    assert response.status_code == 200
    data = response.json()
    assert "report_date" in data
    assert "total_properties" in data
    assert "opportunities" in data

def test_analyze_property_endpoint():
    property_data = {
        "address": "123 Test St",
        "listing_price": 150000,
        "days_on_market": 45,
        "property_type": "House",
        "square_footage": 1500,
        "property_history": "N/A"
    }
    response = client.post("/analyze?avg_comp_price=200000", json=property_data)
    assert response.status_code == 200
    data = response.json()
    assert "is_opportunity" in data
    assert "investment_score" in data
