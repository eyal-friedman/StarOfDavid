from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from src.core.config import settings
from src.services.web_scraper import fetch_property_data
from src.services.analysis_engine import analyze_property
from src.services.reporting import generate_daily_report

app = FastAPI(title="StarOfDavid API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for the local prototype
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "StarOfDavid API is running"}

@app.get("/report/daily")
def get_daily_report(username: str = None, password: str = None):
    """
    Triggers the full workflow: Scrape -> Analyze -> Report.
    """
    try:
        # 1. Scrape data
        # Use provided credentials if available, otherwise fall back to settings
        scrape_user = username if username else settings.MLS_USERNAME
        scrape_pass = password if password else settings.MLS_PASSWORD

        mls_data = fetch_property_data(
            platform="MLS",
            username=scrape_user,
            password=scrape_pass,
            url="http://example-mls.com"
        )
        
        # 2. Analyze data
        # In a real app, we'd fetch avg_comp_price from a DB or API
        avg_comp_price = 200000 
        
        analyses = []
        for prop in mls_data:
            analysis = analyze_property(prop, avg_comp_price)
            # Merge property data with analysis
            combined = {**prop, **analysis}
            analyses.append(combined)
            
        # 3. Generate Report
        report = generate_daily_report(analyses)
        
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze")
def analyze_property_endpoint(property_data: dict, avg_comp_price: float = 200000):
    """
    Analyzes a single property.
    """
    return analyze_property(property_data, avg_comp_price)
