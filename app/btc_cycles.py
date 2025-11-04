"""
Bitcoin Cycle Intelligence - Halving, 4-Year Cycles, Market Phases
Critical for institutional investors and hedge funds
"""

import pandas as pd
from datetime import datetime, timedelta

# Bitcoin Halving Dates (Historical and Projected)
HALVING_DATES = [
    {"date": "2012-11-28", "block": 210000, "reward_before": 50, "reward_after": 25, "cycle": 1},
    {"date": "2016-07-09", "block": 420000, "reward_before": 25, "reward_after": 12.5, "cycle": 2},
    {"date": "2020-05-11", "block": 630000, "reward_before": 12.5, "reward_after": 6.25, "cycle": 3},
    {"date": "2024-04-20", "block": 840000, "reward_before": 6.25, "reward_after": 3.125, "cycle": 4},
    {"date": "2028-04-01", "block": 1050000, "reward_before": 3.125, "reward_after": 1.5625, "cycle": 5, "projected": True},  # Projected
]

def get_halving_info():
    """Get all halving information"""
    return {
        "halvings": HALVING_DATES,
        "total_halvings": len([h for h in HALVING_DATES if not h.get("projected", False)]),
        "next_halving": next((h for h in HALVING_DATES if h.get("projected", False)), None)
    }

def get_current_cycle():
    """Determine which halving cycle we're currently in"""
    today = datetime.now()
    
    for i, halving in enumerate(HALVING_DATES):
        halving_date = datetime.strptime(halving["date"], "%Y-%m-%d")
        
        # Check if we're after this halving but before the next one
        if i < len(HALVING_DATES) - 1:
            next_halving_date = datetime.strptime(HALVING_DATES[i + 1]["date"], "%Y-%m-%d")
            if halving_date <= today < next_halving_date:
                days_since_halving = (today - halving_date).days
                days_until_next = (next_halving_date - today).days
                
                return {
                    "current_cycle": halving["cycle"],
                    "cycle_start": halving["date"],
                    "cycle_end": HALVING_DATES[i + 1]["date"],
                    "days_since_halving": days_since_halving,
                    "days_until_next_halving": days_until_next,
                    "progress_pct": round((days_since_halving / (days_since_halving + days_until_next)) * 100, 1),
                    "current_reward": halving["reward_after"]
                }
    
    # If we're after the last projected halving
    last_halving = HALVING_DATES[-1]
    return {
        "current_cycle": last_halving["cycle"],
        "cycle_start": last_halving["date"],
        "status": "In current cycle"
    }

def get_cycle_year_phase(date):
    """
    Determine which year of the 4-year cycle a date falls in
    Returns: 1, 2, 3, or 4
    Year 1: Halving year
    Year 2: Post-halving year (historically bullish)
    Year 3: Pre-halving year
    Year 4: Halving year (next cycle)
    """
    for i, halving in enumerate(HALVING_DATES):
        halving_date = datetime.strptime(halving["date"], "%Y-%m-%d")
        
        if i < len(HALVING_DATES) - 1:
            next_halving_date = datetime.strptime(HALVING_DATES[i + 1]["date"], "%Y-%m-%d")
            
            if halving_date <= date < next_halving_date:
                days_since = (date - halving_date).days
                cycle_year = min(4, (days_since // 365) + 1)
                
                return {
                    "cycle": halving["cycle"],
                    "cycle_year": cycle_year,
                    "phase": get_phase_name(cycle_year),
                    "halving_date": halving["date"]
                }
    
    return None

def get_phase_name(cycle_year):
    """Get descriptive phase name"""
    phases = {
        1: "Halving Year (Accumulation)",
        2: "Post-Halving (Bull Run)",
        3: "Pre-Halving (Consolidation)",
        4: "Halving Year (Accumulation)"
    }
    return phases.get(cycle_year, "Unknown")

def is_halving_year(year):
    """Check if a specific year had a halving"""
    for halving in HALVING_DATES:
        if not halving.get("projected", False):
            halving_year = datetime.strptime(halving["date"], "%Y-%m-%d").year
            if halving_year == year:
                return True
    return False

def get_days_since_halving(date):
    """Get number of days since last halving for a given date"""
    date_dt = pd.to_datetime(date)
    
    for i in range(len(HALVING_DATES) - 1, -1, -1):
        halving_date = datetime.strptime(HALVING_DATES[i]["date"], "%Y-%m-%d")
        halving_date = pd.to_datetime(halving_date)
        
        if date_dt >= halving_date:
            return (date_dt - halving_date).days
    
    return None

def get_days_until_halving(date):
    """Get number of days until next halving for a given date"""
    date_dt = pd.to_datetime(date)
    
    for halving in HALVING_DATES:
        halving_date = datetime.strptime(halving["date"], "%Y-%m-%d")
        halving_date = pd.to_datetime(halving_date)
        
        if date_dt < halving_date:
            return (halving_date - date_dt).days
    
    return None

def analyze_halving_performance(df, period_days_before=180, period_days_after=365):
    """
    Analyze Bitcoin performance around halving events
    period_days_before: Days before halving to analyze
    period_days_after: Days after halving to analyze
    """
    results = []
    
    for halving in HALVING_DATES:
        if halving.get("projected", False):
            continue
            
        halving_date = pd.to_datetime(halving["date"])
        
        # Get data before halving
        before_start = halving_date - timedelta(days=period_days_before)
        before_data = df[(df["Date"] >= before_start) & (df["Date"] < halving_date)].sort_values("Date")
        
        # Get data after halving
        after_end = halving_date + timedelta(days=period_days_after)
        after_data = df[(df["Date"] >= halving_date) & (df["Date"] <= after_end)].sort_values("Date")
        
        result = {
            "cycle": halving["cycle"],
            "halving_date": halving["date"],
            "block": halving["block"]
        }
        
        # Calculate returns before halving
        if len(before_data) > 0:
            before_return = (before_data.iloc[-1]["Close"] - before_data.iloc[0]["Open"]) / before_data.iloc[0]["Open"]
            result["return_before_halving"] = round(before_return * 100, 2)
            result["price_before"] = round(before_data.iloc[-1]["Close"], 2)
        
        # Calculate returns after halving
        if len(after_data) > 0:
            after_return = (after_data.iloc[-1]["Close"] - after_data.iloc[0]["Open"]) / after_data.iloc[0]["Open"]
            result["return_after_halving"] = round(after_return * 100, 2)
            result["price_after"] = round(after_data.iloc[-1]["Close"], 2)
        
        results.append(result)
    
    return {
        "period_before_days": period_days_before,
        "period_after_days": period_days_after,
        "halvings_analyzed": results,
        "avg_return_before": round(sum(r.get("return_before_halving", 0) for r in results) / len(results), 2),
        "avg_return_after": round(sum(r.get("return_after_halving", 0) for r in results) / len(results), 2)
    }

def get_cycle_year_statistics(df):
    """
    Analyze performance by cycle year (Year 1, 2, 3, 4 of 4-year cycle)
    """
    cycle_data = {1: [], 2: [], 3: [], 4: []}
    
    # Analyze each year in the dataset
    for year in df["Year"].unique():
        year_data = df[df["Year"] == year].sort_values("Date")
        
        if len(year_data) == 0:
            continue
        
        # Get mid-year date to determine cycle position
        mid_year_date = datetime(year, 7, 1)
        cycle_info = get_cycle_year_phase(mid_year_date)
        
        if cycle_info:
            cycle_year = cycle_info["cycle_year"]
            
            # Calculate yearly return
            first_open = year_data.iloc[0]["Open"]
            last_close = year_data.iloc[-1]["Close"]
            yearly_return = (last_close - first_open) / first_open
            
            cycle_data[cycle_year].append({
                "year": year,
                "return": yearly_return,
                "cycle": cycle_info["cycle"]
            })
    
    # Calculate statistics for each cycle year
    statistics = {}
    for cycle_year in [1, 2, 3, 4]:
        returns = [d["return"] for d in cycle_data[cycle_year]]
        
        if len(returns) > 0:
            positive = sum(1 for r in returns if r > 0)
            statistics[f"year_{cycle_year}"] = {
                "phase": get_phase_name(cycle_year),
                "probability": round(positive / len(returns), 2),
                "avg_return": round(sum(returns) / len(returns) * 100, 2),
                "total_occurrences": len(returns),
                "positive_years": positive,
                "years_analyzed": [d["year"] for d in cycle_data[cycle_year]]
            }
    
    return {
        "cycle_year_stats": statistics,
        "description": "4-Year Bitcoin Cycle Analysis",
        "theory": {
            "year_1": "Halving year - Typically accumulation phase, moderate returns",
            "year_2": "Post-halving - Historically strongest bull run phase",
            "year_3": "Mid-cycle - Consolidation and preparation",
            "year_4": "Pre-halving - Building momentum for next cycle"
        }
    }

def is_in_pre_halving_window(date, months_before=6):
    """Check if date is within X months before a halving"""
    date_dt = pd.to_datetime(date)
    
    for halving in HALVING_DATES:
        halving_date = pd.to_datetime(halving["date"])
        pre_halving_start = halving_date - timedelta(days=30 * months_before)
        
        if pre_halving_start <= date_dt < halving_date:
            return True
    
    return False

def is_in_post_halving_window(date, months_after=12):
    """Check if date is within X months after a halving"""
    date_dt = pd.to_datetime(date)
    
    for halving in HALVING_DATES:
        halving_date = pd.to_datetime(halving["date"])
        post_halving_end = halving_date + timedelta(days=30 * months_after)
        
        if halving_date <= date_dt < post_halving_end:
            return True
    
    return False

def get_halving_proximity_analysis(df):
    """Analyze performance based on proximity to halving events"""
    
    # Categorize all months by proximity to halving
    pre_halving_returns = []
    post_halving_returns = []
    mid_cycle_returns = []
    
    for year in df["Year"].unique():
        for month in range(1, 13):
            month_data = df[(df["Year"] == year) & (df["Month"] == month)].sort_values("Date")
            
            if len(month_data) == 0:
                continue
            
            mid_month = datetime(year, month, 15)
            
            first_open = month_data.iloc[0]["Open"]
            last_close = month_data.iloc[-1]["Close"]
            monthly_return = (last_close - first_open) / first_open
            
            if is_in_pre_halving_window(mid_month, months_before=6):
                pre_halving_returns.append(monthly_return)
            elif is_in_post_halving_window(mid_month, months_after=12):
                post_halving_returns.append(monthly_return)
            else:
                mid_cycle_returns.append(monthly_return)
    
    return {
        "pre_halving_6months": {
            "avg_return": round(sum(pre_halving_returns) / len(pre_halving_returns) * 100, 2) if pre_halving_returns else 0,
            "probability": round(sum(1 for r in pre_halving_returns if r > 0) / len(pre_halving_returns), 2) if pre_halving_returns else 0,
            "total_periods": len(pre_halving_returns)
        },
        "post_halving_12months": {
            "avg_return": round(sum(post_halving_returns) / len(post_halving_returns) * 100, 2) if post_halving_returns else 0,
            "probability": round(sum(1 for r in post_halving_returns if r > 0) / len(post_halving_returns), 2) if post_halving_returns else 0,
            "total_periods": len(post_halving_returns)
        },
        "mid_cycle": {
            "avg_return": round(sum(mid_cycle_returns) / len(mid_cycle_returns) * 100, 2) if mid_cycle_returns else 0,
            "probability": round(sum(1 for r in mid_cycle_returns if r > 0) / len(mid_cycle_returns), 2) if mid_cycle_returns else 0,
            "total_periods": len(mid_cycle_returns)
        },
        "insight": "Post-halving periods typically show highest returns, pre-halving shows accumulation"
    }

def detect_bull_bear_market(df, sma_period=200):
    """
    Detect bull/bear market phases using 200-day SMA
    Price above 200-day SMA = Bull Market
    Price below 200-day SMA = Bear Market
    """
    daily_data = df.groupby(df["Date"].dt.date).agg({
        "Close": "last"
    }).reset_index()
    
    daily_data["SMA_200"] = daily_data["Close"].rolling(window=sma_period).mean()
    daily_data["Market_Phase"] = daily_data.apply(
        lambda row: "Bull" if row["Close"] > row["SMA_200"] else "Bear", axis=1
    )
    
    # Current market phase
    current_phase = daily_data.iloc[-1]["Market_Phase"] if len(daily_data) > 0 else "Unknown"
    
    return {
        "current_phase": current_phase,
        "sma_period": sma_period,
        "description": f"Price {'above' if current_phase == 'Bull' else 'below'} {sma_period}-day SMA"
    }

def get_all_cycles_summary():
    """Get comprehensive summary of all Bitcoin cycles"""
    cycles = []
    
    for i, halving in enumerate(HALVING_DATES):
        if halving.get("projected", False):
            continue
        
        cycle_info = {
            "cycle_number": halving["cycle"],
            "halving_date": halving["date"],
            "halving_block": halving["block"],
            "reward_reduction": f"{halving['reward_before']} → {halving['reward_after']} BTC",
        }
        
        cycles.append(cycle_info)
    
    current = get_current_cycle()
    
    return {
        "total_cycles": len(cycles),
        "completed_cycles": len(cycles),
        "current_cycle": current,
        "cycle_history": cycles,
        "theory": "Bitcoin's 4-year halving cycle historically drives major bull markets ~12-18 months post-halving"
    }

