def analyze_property(property_data: dict, avg_comp_price: float) -> dict:
    """
    Analyzes a property to determine if it's a good investment opportunity.
    """
    price = property_data.get("listing_price", 0)
    dom = property_data.get("days_on_market", 0)
    
    # Calculate price vs comparables ratio
    price_ratio = price / avg_comp_price if avg_comp_price > 0 else 1
    
    score = 0
    reasons = []
    
    # 1. Days on Market logic
    if dom >= 90:
        score += 4
        reasons.append("High Days on Market (90+)")
    elif dom >= 30:
        score += 2
        reasons.append("Moderate Days on Market (30+)")
        
    # 2. Price vs Comparables logic
    if price_ratio <= 0.8:
        score += 5
        reasons.append("Significantly below market value (20%+)")
    elif price_ratio <= 0.9:
        score += 3
        reasons.append("Below market value (10% - 20%)")
        
    # 3. Price History logic (simple keyword check for now)
    history = property_data.get("property_history", "").lower()
    if "price drop" in history or "reduced" in history:
        score += 2
        reasons.append("Recent price reduction identified")
        
    # Determine if it's an opportunity
    is_opportunity = score >= 7
    
    # Propose strategy
    strategy = "N/A"
    if is_opportunity:
        # Check if any reason contains 'price reduction' or if price ratio is very low
        has_price_drop = any("price reduction" in r.lower() for r in reasons)
        if has_price_drop or price_ratio < 0.8:
            strategy = "Value-Add Opportunity (Fix and Flip)"
        else:
            strategy = "Buy and Hold for Rental Income"
            
    return {
        "is_opportunity": is_opportunity,
        "investment_score": score,
        "reasons": reasons,
        "strategy": strategy,
        "price_ratio": round(price_ratio, 2)
    }
