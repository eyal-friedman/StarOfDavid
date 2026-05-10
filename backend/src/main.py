from fastapi import FastAPI
from src.core.config import settings # Import settings
from src.services.web_scraper import fetch_property_data # Import scraper

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "StarOfDavid API is running"}

@app.get("/scrape_mls")
async def scrape_mls_endpoint():
    # Example endpoint to trigger scraping
    # In a real app, this would be more sophisticated (e.g., background task)
    data = fetch_property_data(
        platform="MLS",
        username=settings.MLS_USERNAME,
        password=settings.MLS_PASSWORD,
        url="http://example-mls.com" # Placeholder URL
    )
    return {"data": data}
