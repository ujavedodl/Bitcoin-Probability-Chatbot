import json
import re

def parse_query(question: str):
    """
    Parse user question to determine intent and extract parameters
    Returns: {"type": query_type, "params": {...}}
    """
    q = question.lower()
    
    # Quick check for ranking questions FIRST
    ranking_keywords = ["rank", "best", "worst", "compare", "most negative", "most positive", 
                       "highest", "lowest", "give most", "perform", "performance"]
    if any(keyword in q for keyword in ranking_keywords):
        if "day" in q:
            return {"type": "rank_days", "params": {}}
        else:
            return {"type": "rank_months", "params": {}}
    
    # Bitcoin cycle-related queries
    if "halving" in q or "halvening" in q:
        if "before" in q or "pre" in q:
            return {"type": "pre_halving_performance", "params": {}}
        elif "after" in q or "post" in q:
            return {"type": "post_halving_performance", "params": {}}
        else:
            return {"type": "halving_info", "params": {}}
    
    if "4 year cycle" in q or "4-year cycle" in q or "four year cycle" in q:
        return {"type": "four_year_cycle", "params": {}}
    
    if "cycle year" in q or "which year of cycle" in q:
        return {"type": "cycle_year_stats", "params": {}}
    
    if "current cycle" in q or "what cycle" in q:
        return {"type": "current_cycle", "params": {}}
    
    if "bull market" in q or "bear market" in q:
        return {"type": "market_phase", "params": {}}
    
    # Month mapping
    months = {
        "january": 1, "jan": 1,
        "february": 2, "feb": 2,
        "march": 3, "mar": 3,
        "april": 4, "apr": 4,
        "may": 5,
        "june": 6, "jun": 6,
        "july": 7, "jul": 7,
        "august": 8, "aug": 8,
        "september": 9, "sep": 9, "sept": 9,
        "october": 10, "oct": 10,
        "november": 11, "nov": 11,
        "december": 12, "dec": 12
    }
    
    days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    
    # Check for first half of month
    if "first half" in q or "1st half" in q:
        for month_name, month_num in months.items():
            if month_name in q:
                return {"type": "month_first_half", "params": {"month": month_num}}
    
    # Check for second half of month
    if "second half" in q or "2nd half" in q:
        for month_name, month_num in months.items():
            if month_name in q:
                return {"type": "month_second_half", "params": {"month": month_num}}
    
    # Check for week of month (e.g., "first week of October", "week 2 of December")
    if "week" in q:
        week_match = re.search(r'week\s*(\d)', q)
        if week_match:
            week_num = int(week_match.group(1))
            for month_name, month_num in months.items():
                if month_name in q:
                    return {"type": "week_of_month", "params": {"month": month_num, "week": week_num}}
        
        # Check for "first week", "second week", etc.
        week_words = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5}
        for word, num in week_words.items():
            if word + " week" in q:
                for month_name, month_num in months.items():
                    if month_name in q:
                        return {"type": "week_of_month", "params": {"month": month_num, "week": num}}
        
        # Check for week of year
        week_of_year_match = re.search(r'week\s*(\d+)', q)
        if week_of_year_match and "month" not in q:
            week_num = int(week_of_year_match.group(1))
            if 1 <= week_num <= 52:
                return {"type": "week_of_year", "params": {"week": week_num}}
    
    # Check for specific date (e.g., "October 15", "15th of October")
    date_match = re.search(r'(\d+)(?:st|nd|rd|th)?', q)
    if date_match:
        day = int(date_match.group(1))
        for month_name, month_num in months.items():
            if month_name in q and 1 <= day <= 31:
                return {"type": "specific_date", "params": {"month": month_num, "day": day}}
    
    # Check for ranking queries FIRST (before specific month checks)
    if ("rank" in q or "best" in q or "worst" in q or "compare" in q or 
        "most negative" in q or "most positive" in q or "highest" in q or "lowest" in q or
        "give most" in q or "perform" in q or "performance" in q):
        if "month" in q:
            return {"type": "rank_months", "params": {}}
        elif "day" in q:
            return {"type": "rank_days", "params": {}}
        else:
            # Default to months if no specific time period mentioned
            return {"type": "rank_months", "params": {}}
    
    # Check for advanced metrics
    if "risk" in q or "sharpe" in q or "drawdown" in q or "volatility" in q:
        for month_name, month_num in months.items():
            if month_name in q:
                return {"type": "advanced_metrics", "params": {"month": month_num}}
    
    # Check for specific month
    for month_name, month_num in months.items():
        if month_name in q:
            return {"type": "month", "params": {"month": month_num}}
    
    # Check for day of week
    for day in days:
        if day in q:
            return {"type": "day_of_week", "params": {"day": day.capitalize()}}
    
    # Check for year
    if "year" in q or "annual" in q:
        return {"type": "year", "params": {}}
    
    # Check for quarter
    if "quarter" in q or "q1" in q or "q2" in q or "q3" in q or "q4" in q:
        quarter_match = re.search(r'q(\d)|quarter\s*(\d)', q)
        if quarter_match:
            quarter = int(quarter_match.group(1) or quarter_match.group(2))
            return {"type": "quarter", "params": {"quarter": quarter}}
    
    # Check for current month
    if "this month" in q or "current month" in q:
        return {"type": "current_month", "params": {}}
    
    # Default: use LLM to understand
    return {"type": "unknown", "params": {}, "original": question}

