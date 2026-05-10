from datetime import datetime

def generate_daily_report(analyses: list) -> dict:
    """
    Generates a summary report from a list of property analyses.
    """
    total_properties = len(analyses)
    opportunities = [a for a in analyses if a.get("is_opportunity")]
    opportunities_count = len(opportunities)
    
    # Calculate some basic statistics
    avg_price = 0
    if total_properties > 0:
        avg_price = sum(a.get("listing_price", 0) for a in analyses) / total_properties
        
    return {
        "report_date": datetime.now().strftime("%Y-%m-%d"),
        "total_properties": total_properties,
        "opportunities_count": opportunities_count,
        "average_listing_price": round(avg_price, 2),
        "opportunities": opportunities,
        "summary": f"Found {opportunities_count} investment opportunities out of {total_properties} properties analyzed."
    }
