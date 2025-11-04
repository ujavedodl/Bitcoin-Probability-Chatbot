from fastapi import FastAPI, Query, HTTPException
from app.analytics import (
    prob_month_positive, 
    prob_second_half_positive,
    prob_first_half_positive,
    prob_year_positive,
    prob_day_of_week_positive,
    prob_quarter_positive,
    get_current_month_performance,
    prob_week_of_month_positive,
    prob_week_of_year_positive,
    prob_specific_date_positive,
    get_advanced_month_metrics,
    get_all_months_ranking,
    get_all_days_ranking,
    df
)
from app.btc_cycles import (
    get_halving_info,
    get_current_cycle,
    get_cycle_year_statistics,
    analyze_halving_performance,
    get_halving_proximity_analysis,
    get_all_cycles_summary,
    detect_bull_bear_market
)
from app.llm import generate_answer
from app.query_parser import parse_query

app = FastAPI(
    title="Bitcoin Probability ChatBot - Enterprise Edition",
    version="2.0.0",
    description="Advanced Bitcoin probability analytics with cycle intelligence for institutional investors"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Bitcoin Probability ChatBot - Enterprise Edition! 🚀",
        "version": "2.0.0",
        "features": [
            "Monthly/Weekly/Daily/Yearly Analysis",
            "Bitcoin Halving Cycle Intelligence",
            "4-Year Cycle Theory Analysis",
            "Advanced Risk Metrics (Sharpe, Drawdown, etc.)",
            "Custom Date Ranges",
            "Market Phase Detection (Bull/Bear)",
            "Ranking & Comparative Analysis"
        ],
        "usage": "GET /ask?question=your_question",
        "examples": {
            "basic": [
                "What is the probability October is green?",
                "What is the probability Monday is positive?",
                "What is the probability next year is green?"
            ],
            "cycles": [
                "What are the Bitcoin halving dates?",
                "What is the 4-year cycle performance?",
                "Are we in a bull or bear market?",
                "What cycle are we in now?"
            ],
            "advanced": [
                "What are the risk metrics for October?",
                "Rank all months by probability",
                "What is the probability of week 2 of October?",
                "What is the probability of October 15?"
            ]
        },
        "endpoints": {
            "/ask": "Ask any probability question",
            "/cycles": "Get Bitcoin cycle information",
            "/ranking/months": "Rank all months",
            "/ranking/days": "Rank all days of week",
            "/health": "Check API health"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "data_rows": len(df),
        "date_range": {
            "start": str(df["Date"].min()),
            "end": str(df["Date"].max())
        }
    }

@app.get("/cycles")
def get_cycles_info():
    """Get comprehensive Bitcoin cycle information"""
    return {
        "halvings": get_halving_info(),
        "current_cycle": get_current_cycle(),
        "all_cycles": get_all_cycles_summary(),
        "market_phase": detect_bull_bear_market(df)
    }

@app.get("/ranking/months")
def rank_months():
    """Get ranking of all months"""
    return get_all_months_ranking()

@app.get("/ranking/days")
def rank_days():
    """Get ranking of all days of week"""
    return get_all_days_ranking()

@app.get("/ask")
def ask(question: str):
    """
    Main endpoint: Ask any probability question about Bitcoin
    Supports natural language queries with cycle intelligence
    """
    if not question:
        raise HTTPException(status_code=400, detail="Question parameter is required")
    
    # Parse the question to understand intent
    parsed = parse_query(question)
    query_type = parsed["type"]
    params = parsed["params"]
    
    data = None
    
    try:
        # ========== BASIC QUERIES ==========
        if query_type == "month":
            data = prob_month_positive(params["month"])
            data["query_type"] = "monthly_probability"
            
        elif query_type == "month_first_half":
            data = prob_first_half_positive(params["month"])
            data["query_type"] = "first_half_probability"
            
        elif query_type == "month_second_half":
            data = prob_second_half_positive(params["month"])
            data["query_type"] = "second_half_probability"
            
        elif query_type == "year":
            data = prob_year_positive()
            data["query_type"] = "yearly_probability"
            
        elif query_type == "day_of_week":
            data = prob_day_of_week_positive(params["day"])
            data["query_type"] = "day_of_week_probability"
            
        elif query_type == "quarter":
            data = prob_quarter_positive(params["quarter"])
            data["query_type"] = "quarterly_probability"
            
        elif query_type == "current_month":
            data = get_current_month_performance()
            data["query_type"] = "current_month_status"
        
        # ========== ADVANCED TIME PERIODS ==========
        elif query_type == "week_of_month":
            data = prob_week_of_month_positive(params["month"], params["week"])
            data["query_type"] = "week_of_month_probability"
            
        elif query_type == "week_of_year":
            data = prob_week_of_year_positive(params["week"])
            data["query_type"] = "week_of_year_probability"
            
        elif query_type == "specific_date":
            data = prob_specific_date_positive(params["month"], params["day"])
            data["query_type"] = "specific_date_probability"
        
        # ========== CYCLE INTELLIGENCE ==========
        elif query_type == "halving_info":
            data = get_halving_info()
            data["query_type"] = "halving_information"
            
        elif query_type == "current_cycle":
            data = get_current_cycle()
            data["query_type"] = "current_cycle_status"
            
        elif query_type == "four_year_cycle":
            data = get_cycle_year_statistics(df)
            data["query_type"] = "four_year_cycle_analysis"
            
        elif query_type == "cycle_year_stats":
            data = get_cycle_year_statistics(df)
            data["query_type"] = "cycle_year_statistics"
            
        elif query_type == "pre_halving_performance":
            analysis = get_halving_proximity_analysis(df)
            data = analysis["pre_halving_6months"]
            data["period"] = "6 months before halving"
            data["query_type"] = "pre_halving_performance"
            
        elif query_type == "post_halving_performance":
            analysis = get_halving_proximity_analysis(df)
            data = analysis["post_halving_12months"]
            data["period"] = "12 months after halving"
            data["query_type"] = "post_halving_performance"
            data["full_analysis"] = analyze_halving_performance(df)
            
        elif query_type == "market_phase":
            data = detect_bull_bear_market(df)
            data["query_type"] = "market_phase_detection"
        
        # ========== ADVANCED METRICS ==========
        elif query_type == "advanced_metrics":
            data = get_advanced_month_metrics(params["month"])
            data["query_type"] = "advanced_risk_metrics"
            
        elif query_type == "rank_months":
            data = get_all_months_ranking()
            data["query_type"] = "month_rankings"
            
        elif query_type == "rank_days":
            data = get_all_days_ranking()
            data["query_type"] = "day_rankings"
        
        else:
            return {
                "error": "I couldn't understand your question.",
                "suggestion": "Try asking about:",
                "examples": {
                    "basic": [
                        "What's the probability October is green?",
                        "What's the probability Monday is positive?",
                        "What's the probability next year is green?"
                    ],
                    "cycles": [
                        "What are the halving dates?",
                        "What is the 4-year cycle performance?",
                        "What cycle are we in now?"
                    ],
                    "advanced": [
                        "What are the risk metrics for October?",
                        "Rank all months by probability"
                    ]
                }
            }
        
        # Generate natural language answer using LLM
        answer = generate_answer(question, data)
        
        return {
            "question": question,
            "answer": answer,
            "data": data,
            "query_type": query_type
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing query: {str(e)}"
        )

@app.get("/advanced/month/{month}")
def get_month_advanced_metrics(month: int):
    """
    Get comprehensive hedge fund metrics for a specific month
    month: 1-12
    """
    if not 1 <= month <= 12:
        raise HTTPException(status_code=400, detail="Month must be between 1 and 12")
    
    return get_advanced_month_metrics(month)

@app.get("/cycles/halving-performance")
def halving_performance(days_before: int = 180, days_after: int = 365):
    """
    Analyze Bitcoin performance around halving events
    days_before: Days before halving to analyze (default 180)
    days_after: Days after halving to analyze (default 365)
    """
    return analyze_halving_performance(df, days_before, days_after)

@app.get("/cycles/proximity-analysis")
def proximity_analysis():
    """Analyze performance based on proximity to halving events"""
    return get_halving_proximity_analysis(df)

@app.get("/cycles/four-year-analysis")
def four_year_analysis():
    """Get comprehensive 4-year cycle analysis"""
    return get_cycle_year_statistics(df)
