import pytest
from src.services.reporting import generate_daily_report

def test_generate_daily_report():
    # Mock analysis results
    analyses = [
        {
            "address": "123 Opportunity Lane",
            "is_opportunity": True,
            "investment_score": 9,
            "strategy": "Value-Add Opportunity (Fix and Flip)",
            "listing_price": 250000
        },
        {
            "address": "456 Regular St",
            "is_opportunity": False,
            "investment_score": 3,
            "strategy": "N/A",
            "listing_price": 300000
        }
    ]
    
    report = generate_daily_report(analyses)
    
    assert report["total_properties"] == 2
    assert report["opportunities_count"] == 1
    assert "123 Opportunity Lane" in str(report["opportunities"])
    assert report["report_date"] is not None
