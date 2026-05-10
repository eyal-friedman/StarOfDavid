import pytest
from src.services.analysis_engine import analyze_property

def test_analyze_property_opportunity():
    # Mock property data
    property_data = {
        "address": "123 Opportunity Lane",
        "listing_price": 250000,
        "days_on_market": 45,
        "property_type": "Single-Family",
        "square_footage": 2000,
        "property_history": "Price drop from 275000"
    }
    # Mock comparables average
    avg_comp_price = 300000
    
    analysis = analyze_property(property_data, avg_comp_price)
    
    assert analysis["is_opportunity"] is True
    assert analysis["investment_score"] >= 7
    assert "Value-Add Opportunity" in analysis["strategy"]

def test_analyze_property_not_opportunity():
    property_data = {
        "address": "456 Regular St",
        "listing_price": 300000,
        "days_on_market": 10,
        "property_type": "Single-Family",
        "square_footage": 2000,
        "property_history": "New listing"
    }
    avg_comp_price = 280000 # Priced above comps
    
    analysis = analyze_property(property_data, avg_comp_price)
    
    assert analysis["is_opportunity"] is False
    assert analysis["investment_score"] < 5
