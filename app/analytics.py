import pandas as pd
import numpy as np
from datetime import datetime, timedelta

df = pd.read_csv("data/BTC_Historical_Data.csv")
df["Timestamp"] = pd.to_datetime(df["Timestamp"], unit='s')
df = df.rename(columns={"Timestamp": "Date"})
df = df.sort_values("Date")
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["DayOfWeek"] = df["Date"].dt.dayofweek  # Monday=0, Sunday=6
df["DayName"] = df["Date"].dt.day_name()
df["Week"] = df["Date"].dt.isocalendar().week
df["Quarter"] = df["Date"].dt.quarter
df["DayOfMonth"] = df["Date"].dt.day

# Calculate daily returns for advanced metrics
daily_df = df.groupby(df["Date"].dt.date).agg({
    "Open": "first",
    "High": "max",
    "Low": "min",
    "Close": "last",
    "Volume": "sum"
}).reset_index()
daily_df.columns = ["Date", "Open", "High", "Low", "Close", "Volume"]
daily_df["Date"] = pd.to_datetime(daily_df["Date"])
daily_df["Return"] = (daily_df["Close"] - daily_df["Open"]) / daily_df["Open"]
daily_df["Log_Return"] = np.log(daily_df["Close"] / daily_df["Open"])

def prob_month_positive(month: int):
    # For minute-by-minute data, calculate monthly return as:
    # (Last Close - First Open) / First Open
    monthly_data = df[df["Month"] == month].copy()
    
    monthly_returns = []
    for year in monthly_data["Year"].unique():
        year_month_data = monthly_data[monthly_data["Year"] == year].sort_values("Date")
        if len(year_month_data) == 0:
            continue
        
        first_open = year_month_data.iloc[0]["Open"]
        last_close = year_month_data.iloc[-1]["Close"]
        
        if first_open > 0:  # Avoid division by zero
            monthly_return = (last_close - first_open) / first_open
            monthly_returns.append(monthly_return)
    
    monthly_returns = pd.Series(monthly_returns)
    positive = (monthly_returns > 0).sum()
    total = len(monthly_returns)
    probability = round(positive / total, 2)
    avg_gain = round(monthly_returns.mean() * 100, 2)
    return {"month": month, "probability": probability, "avg_gain": avg_gain}

def prob_second_half_positive(month: int):
    results = []
    for year in df["Year"].unique():
        sub = df[(df["Year"] == year) & (df["Month"] == month)].sort_values("Date")
        if len(sub) == 0:
            continue
        
        # Filter for second half (day >= 16)
        second_half = sub[sub["Date"].dt.day >= 16].sort_values("Date")
        if len(second_half) == 0:
            continue
        
        first_open = second_half.iloc[0]["Open"]
        last_close = second_half.iloc[-1]["Close"]
        
        if first_open > 0:  # Avoid division by zero
            ret = (last_close - first_open) / first_open
            results.append(ret)
    
    if len(results) == 0:
        return {"month": month, "probability": 0, "avg_gain": 0}
    
    results = pd.Series(results)
    prob = round((results > 0).sum() / len(results), 2)
    avg_gain = round(results.mean() * 100, 2)
    return {"month": month, "probability": prob, "avg_gain": avg_gain}

def prob_year_positive():
    """Calculate probability that a full year is positive"""
    yearly_returns = []
    for year in df["Year"].unique():
        year_data = df[df["Year"] == year].sort_values("Date")
        if len(year_data) == 0:
            continue
        
        first_open = year_data.iloc[0]["Open"]
        last_close = year_data.iloc[-1]["Close"]
        
        if first_open > 0:
            yearly_return = (last_close - first_open) / first_open
            yearly_returns.append({"year": year, "return": yearly_return})
    
    if len(yearly_returns) == 0:
        return {"probability": 0, "avg_gain": 0, "total_years": 0}
    
    returns_series = pd.Series([x["return"] for x in yearly_returns])
    positive = (returns_series > 0).sum()
    total = len(returns_series)
    prob = round(positive / total, 2)
    avg_gain = round(returns_series.mean() * 100, 2)
    
    return {"probability": prob, "avg_gain": avg_gain, "total_years": total, "positive_years": int(positive)}

def prob_day_of_week_positive(day_name: str):
    """Calculate probability that a specific day of week is positive
    day_name: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday
    """
    day_data = df[df["DayName"].str.lower() == day_name.lower()].copy()
    
    if len(day_data) == 0:
        return {"day": day_name, "probability": 0, "avg_gain": 0, "total_days": 0}
    
    # Group by date to get daily returns
    daily_returns = []
    for date in day_data["Date"].dt.date.unique():
        date_data = day_data[day_data["Date"].dt.date == date].sort_values("Date")
        if len(date_data) == 0:
            continue
        
        first_open = date_data.iloc[0]["Open"]
        last_close = date_data.iloc[-1]["Close"]
        
        if first_open > 0:
            daily_return = (last_close - first_open) / first_open
            daily_returns.append(daily_return)
    
    if len(daily_returns) == 0:
        return {"day": day_name, "probability": 0, "avg_gain": 0, "total_days": 0}
    
    returns_series = pd.Series(daily_returns)
    positive = (returns_series > 0).sum()
    total = len(returns_series)
    prob = round(positive / total, 2)
    avg_gain = round(returns_series.mean() * 100, 2)
    
    return {"day": day_name, "probability": prob, "avg_gain": avg_gain, "total_days": total, "positive_days": int(positive)}

def prob_quarter_positive(quarter: int):
    """Calculate probability that a specific quarter is positive
    quarter: 1 (Jan-Mar), 2 (Apr-Jun), 3 (Jul-Sep), 4 (Oct-Dec)
    """
    df["Quarter"] = df["Date"].dt.quarter
    quarter_data = df[df["Quarter"] == quarter]
    
    quarterly_returns = []
    for year in quarter_data["Year"].unique():
        year_quarter_data = quarter_data[quarter_data["Year"] == year].sort_values("Date")
        if len(year_quarter_data) == 0:
            continue
        
        first_open = year_quarter_data.iloc[0]["Open"]
        last_close = year_quarter_data.iloc[-1]["Close"]
        
        if first_open > 0:
            quarterly_return = (last_close - first_open) / first_open
            quarterly_returns.append(quarterly_return)
    
    if len(quarterly_returns) == 0:
        return {"quarter": quarter, "probability": 0, "avg_gain": 0}
    
    returns_series = pd.Series(quarterly_returns)
    positive = (returns_series > 0).sum()
    total = len(returns_series)
    prob = round(positive / total, 2)
    avg_gain = round(returns_series.mean() * 100, 2)
    
    return {"quarter": quarter, "probability": prob, "avg_gain": avg_gain, "total_quarters": total}

def get_current_month_performance():
    """Get current month performance so far"""
    latest_date = df["Date"].max()
    current_month = latest_date.month
    current_year = latest_date.year
    
    current_month_data = df[(df["Year"] == current_year) & (df["Month"] == current_month)].sort_values("Date")
    
    if len(current_month_data) == 0:
        return {"status": "No data for current month"}
    
    first_open = current_month_data.iloc[0]["Open"]
    last_close = current_month_data.iloc[-1]["Close"]
    
    return_pct = round(((last_close - first_open) / first_open) * 100, 2)
    
    return {
        "month": current_month,
        "year": current_year,
        "return": return_pct,
        "status": "positive" if return_pct > 0 else "negative"
    }

# ========== ADVANCED HEDGE FUND ANALYTICS ==========

def prob_week_of_month_positive(month: int, week: int):
    """
    Calculate probability for specific week of a month (1-5)
    week 1: days 1-7, week 2: days 8-14, week 3: days 15-21, week 4: days 22-28, week 5: days 29-31
    """
    day_ranges = {
        1: (1, 7),
        2: (8, 14),
        3: (15, 21),
        4: (22, 28),
        5: (29, 31)
    }
    
    if week not in day_ranges:
        return {"error": "Week must be 1-5"}
    
    start_day, end_day = day_ranges[week]
    
    results = []
    for year in df["Year"].unique():
        week_data = df[
            (df["Year"] == year) & 
            (df["Month"] == month) & 
            (df["DayOfMonth"] >= start_day) & 
            (df["DayOfMonth"] <= end_day)
        ].sort_values("Date")
        
        if len(week_data) == 0:
            continue
        
        first_open = week_data.iloc[0]["Open"]
        last_close = week_data.iloc[-1]["Close"]
        
        if first_open > 0:
            ret = (last_close - first_open) / first_open
            results.append(ret)
    
    if len(results) == 0:
        return {"month": month, "week": week, "probability": 0, "avg_gain": 0}
    
    results_series = pd.Series(results)
    positive = (results_series > 0).sum()
    total = len(results_series)
    prob = round(positive / total, 2)
    avg_gain = round(results_series.mean() * 100, 2)
    
    return {
        "month": month,
        "week": week,
        "probability": prob,
        "avg_gain": avg_gain,
        "total_periods": total,
        "positive_periods": int(positive),
        "day_range": f"{start_day}-{end_day}"
    }

def prob_first_half_positive(month: int):
    """Calculate probability for first half of month (days 1-15)"""
    results = []
    for year in df["Year"].unique():
        first_half = df[
            (df["Year"] == year) & 
            (df["Month"] == month) & 
            (df["DayOfMonth"] <= 15)
        ].sort_values("Date")
        
        if len(first_half) == 0:
            continue
        
        first_open = first_half.iloc[0]["Open"]
        last_close = first_half.iloc[-1]["Close"]
        
        if first_open > 0:
            ret = (last_close - first_open) / first_open
            results.append(ret)
    
    if len(results) == 0:
        return {"month": month, "probability": 0, "avg_gain": 0}
    
    results_series = pd.Series(results)
    prob = round((results_series > 0).sum() / len(results_series), 2)
    avg_gain = round(results_series.mean() * 100, 2)
    
    return {"month": month, "probability": prob, "avg_gain": avg_gain, "period": "first_half"}

def prob_week_of_year_positive(week: int):
    """Calculate probability for specific week of year (1-52)"""
    results = []
    for year in df["Year"].unique():
        week_data = df[(df["Year"] == year) & (df["Week"] == week)].sort_values("Date")
        
        if len(week_data) == 0:
            continue
        
        first_open = week_data.iloc[0]["Open"]
        last_close = week_data.iloc[-1]["Close"]
        
        if first_open > 0:
            ret = (last_close - first_open) / first_open
            results.append(ret)
    
    if len(results) == 0:
        return {"week": week, "probability": 0, "avg_gain": 0}
    
    results_series = pd.Series(results)
    prob = round((results_series > 0).sum() / len(results_series), 2)
    avg_gain = round(results_series.mean() * 100, 2)
    
    return {"week": week, "probability": prob, "avg_gain": avg_gain, "total_weeks": len(results)}

def prob_specific_date_positive(month: int, day: int):
    """Calculate probability for specific date (e.g., October 15)"""
    results = []
    for year in df["Year"].unique():
        date_data = df[
            (df["Year"] == year) & 
            (df["Month"] == month) & 
            (df["DayOfMonth"] == day)
        ].sort_values("Date")
        
        if len(date_data) == 0:
            continue
        
        first_open = date_data.iloc[0]["Open"]
        last_close = date_data.iloc[-1]["Close"]
        
        if first_open > 0:
            ret = (last_close - first_open) / first_open
            results.append(ret)
    
    if len(results) == 0:
        return {"month": month, "day": day, "probability": 0, "avg_gain": 0}
    
    results_series = pd.Series(results)
    prob = round((results_series > 0).sum() / len(results_series), 2)
    avg_gain = round(results_series.mean() * 100, 2)
    
    return {
        "month": month,
        "day": day,
        "probability": prob,
        "avg_gain": avg_gain,
        "total_occurrences": len(results)
    }

def get_custom_date_range_stats(start_month: int, start_day: int, end_month: int, end_day: int):
    """Calculate probability for custom date range across all years"""
    results = []
    
    for year in df["Year"].unique():
        # Create date range for this year
        try:
            start_date = pd.Timestamp(year=year, month=start_month, day=start_day)
            end_date = pd.Timestamp(year=year, month=end_month, day=end_day)
            
            range_data = df[
                (df["Date"] >= start_date) & 
                (df["Date"] <= end_date)
            ].sort_values("Date")
            
            if len(range_data) == 0:
                continue
            
            first_open = range_data.iloc[0]["Open"]
            last_close = range_data.iloc[-1]["Close"]
            
            if first_open > 0:
                ret = (last_close - first_open) / first_open
                results.append(ret)
        except:
            continue
    
    if len(results) == 0:
        return {"probability": 0, "avg_gain": 0}
    
    results_series = pd.Series(results)
    prob = round((results_series > 0).sum() / len(results_series), 2)
    avg_gain = round(results_series.mean() * 100, 2)
    
    return {
        "start": f"{start_month}/{start_day}",
        "end": f"{end_month}/{end_day}",
        "probability": prob,
        "avg_gain": avg_gain,
        "total_periods": len(results)
    }

def calculate_risk_metrics(returns_series):
    """Calculate comprehensive risk metrics for hedge funds"""
    if len(returns_series) == 0:
        return {}
    
    returns = returns_series.dropna()
    
    # Basic stats
    mean_return = returns.mean()
    std_return = returns.std()
    
    # Sharpe Ratio (assuming 0% risk-free rate for crypto)
    sharpe_ratio = (mean_return / std_return) * np.sqrt(252) if std_return > 0 else 0
    
    # Max Drawdown
    cumulative = (1 + returns).cumprod()
    running_max = cumulative.expanding().max()
    drawdown = (cumulative - running_max) / running_max
    max_drawdown = drawdown.min()
    
    # Win Rate
    win_rate = (returns > 0).sum() / len(returns)
    
    # Positive/Negative stats
    positive_returns = returns[returns > 0]
    negative_returns = returns[returns < 0]
    
    avg_win = positive_returns.mean() if len(positive_returns) > 0 else 0
    avg_loss = negative_returns.mean() if len(negative_returns) > 0 else 0
    
    # Win/Loss Ratio
    win_loss_ratio = abs(avg_win / avg_loss) if avg_loss != 0 else 0
    
    # Consecutive wins/losses
    consecutive_wins = 0
    consecutive_losses = 0
    current_streak = 0
    max_win_streak = 0
    max_loss_streak = 0
    
    for ret in returns:
        if ret > 0:
            if current_streak > 0:
                current_streak += 1
            else:
                current_streak = 1
            max_win_streak = max(max_win_streak, current_streak)
        elif ret < 0:
            if current_streak < 0:
                current_streak -= 1
            else:
                current_streak = -1
            max_loss_streak = max(max_loss_streak, abs(current_streak))
        else:
            current_streak = 0
    
    return {
        "mean_return": round(mean_return * 100, 2),
        "volatility": round(std_return * 100, 2),
        "sharpe_ratio": round(sharpe_ratio, 2),
        "max_drawdown": round(max_drawdown * 100, 2),
        "win_rate": round(win_rate * 100, 2),
        "avg_win": round(avg_win * 100, 2),
        "avg_loss": round(avg_loss * 100, 2),
        "win_loss_ratio": round(win_loss_ratio, 2),
        "max_win_streak": int(max_win_streak),
        "max_loss_streak": int(max_loss_streak),
        "total_trades": len(returns),
        "winning_trades": int((returns > 0).sum()),
        "losing_trades": int((returns < 0).sum())
    }

def get_advanced_month_metrics(month: int):
    """Get comprehensive hedge fund metrics for a specific month"""
    monthly_returns = []
    for year in df["Year"].unique():
        year_month_data = df[(df["Year"] == year) & (df["Month"] == month)].sort_values("Date")
        if len(year_month_data) == 0:
            continue
        
        first_open = year_month_data.iloc[0]["Open"]
        last_close = year_month_data.iloc[-1]["Close"]
        
        if first_open > 0:
            ret = (last_close - first_open) / first_open
            monthly_returns.append(ret)
    
    if len(monthly_returns) == 0:
        return {"error": "No data"}
    
    returns_series = pd.Series(monthly_returns)
    
    # Basic probability
    positive = (returns_series > 0).sum()
    total = len(returns_series)
    probability = round(positive / total, 2)
    
    # Risk metrics
    risk_metrics = calculate_risk_metrics(returns_series)
    
    # Percentiles
    percentiles = {
        "p10": round(returns_series.quantile(0.10) * 100, 2),
        "p25": round(returns_series.quantile(0.25) * 100, 2),
        "p50": round(returns_series.quantile(0.50) * 100, 2),
        "p75": round(returns_series.quantile(0.75) * 100, 2),
        "p90": round(returns_series.quantile(0.90) * 100, 2)
    }
    
    # Best and worst
    best_year = df[df["Month"] == month].groupby("Year").apply(
        lambda x: (x.iloc[-1]["Close"] - x.iloc[0]["Open"]) / x.iloc[0]["Open"]
    ).idxmax()
    worst_year = df[df["Month"] == month].groupby("Year").apply(
        lambda x: (x.iloc[-1]["Close"] - x.iloc[0]["Open"]) / x.iloc[0]["Open"]
    ).idxmin()
    
    return {
        "month": month,
        "probability": probability,
        "avg_gain": round(returns_series.mean() * 100, 2),
        "risk_metrics": risk_metrics,
        "percentiles": percentiles,
        "best_performance": {
            "year": int(best_year),
            "return": round(returns_series.max() * 100, 2)
        },
        "worst_performance": {
            "year": int(worst_year),
            "return": round(returns_series.min() * 100, 2)
        },
        "total_years_analyzed": total
    }

def conditional_probability(condition_type: str, condition_value: any, target_type: str, target_value: any):
    """
    Calculate conditional probability: P(target | condition)
    Example: "If September is red, what's the probability October is green?"
    """
    # This is a placeholder for conditional probability logic
    # Implementation depends on specific conditions
    return {"status": "Feature in development", "description": "Conditional probabilities coming soon"}

def get_all_months_ranking():
    """Rank all months by probability and return"""
    months = ["January", "February", "March", "April", "May", "June", 
              "July", "August", "September", "October", "November", "December"]
    
    rankings = []
    for month_num in range(1, 13):
        result = prob_month_positive(month_num)
        rankings.append({
            "month": months[month_num - 1],
            "month_number": month_num,
            "probability": result["probability"],
            "avg_gain": result["avg_gain"]
        })
    
    # Sort by probability
    rankings_by_prob = sorted(rankings, key=lambda x: x["probability"], reverse=True)
    rankings_by_gain = sorted(rankings, key=lambda x: x["avg_gain"], reverse=True)
    
    return {
        "by_probability": rankings_by_prob,
        "by_avg_gain": rankings_by_gain
    }

def get_all_days_ranking():
    """Rank all days of week by probability"""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    
    rankings = []
    for day in days:
        result = prob_day_of_week_positive(day)
        rankings.append({
            "day": day,
            "probability": result["probability"],
            "avg_gain": result["avg_gain"]
        })
    
    rankings_sorted = sorted(rankings, key=lambda x: x["probability"], reverse=True)
    
    return {"rankings": rankings_sorted}
