import pytest
from src.services.web_scraper import fetch_property_data

def test_fetch_property_data_returns_list():
    # Test with dummy data
    data = fetch_property_data(
        platform="TestPlatform",
        username="user",
        password="pass",
        url="http://example.com"
    )
    assert isinstance(data, list)
    assert len(data) > 0
    assert "listing_price" in data[0]
    assert "days_on_market" in data[0]

def test_fetch_property_data_structure():
    data = fetch_property_data(
        platform="MLS",
        username="user",
        password="pass",
        url="http://example.com"
    )
    property_item = data[0]
    required_keys = ["listing_price", "days_on_market", "property_type", "square_footage", "property_history"]
    for key in required_keys:
        assert key in property_item
