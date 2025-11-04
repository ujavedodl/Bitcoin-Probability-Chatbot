"""
Comprehensive Test Suite for Bitcoin Probability ChatBot - Hedge Fund Edition
Tests all features including cycle intelligence, advanced metrics, and rankings
"""

import requests
import json

BASE_URL = "http://localhost:8001"

print("=" * 100)
print("BITCOIN PROBABILITY CHATBOT - HEDGE FUND EDITION - COMPREHENSIVE TEST SUITE")
print("=" * 100)
print()

def test_endpoint(name, url, description):
    """Test a single endpoint"""
    print(f"\n{'='*100}")
    print(f"TEST: {name}")
    print(f"Description: {description}")
    print(f"URL: {url}")
    print("-" * 100)
    
    try:
        response = requests.get(url, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ SUCCESS - Status: {response.status_code}")
            print(f"\nResponse Preview:")
            print(json.dumps(result, indent=2)[:1000])  # First 1000 chars
            if len(json.dumps(result)) > 1000:
                print("... (truncated)")
            return True
        else:
            print(f"❌ FAILED - Status: {response.status_code}")
            print(f"Error: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ ERROR: Server not running. Please start:")
        print("   uvicorn app.main:app --reload --port 8001")
        return False
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

# Track results
results = {"passed": 0, "failed": 0}

# ========== BASIC QUERIES ==========
print("\n" + "🔷" * 50)
print("SECTION 1: BASIC PROBABILITY QUERIES")
print("🔷" * 50)

tests = [
    ("Monthly Probability", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20October%20is%20green",
     "Test monthly probability calculation"),
    
    ("First Half of Month", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20first%20half%20of%20October%20is%20green",
     "Test first half of month analysis"),
    
    ("Second Half of Month", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20second%20half%20of%20October%20is%20positive",
     "Test second half of month analysis"),
    
    ("Day of Week", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20Monday%20is%20green",
     "Test day of week probability"),
    
    ("Yearly Probability", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20next%20year%20is%20positive",
     "Test yearly probability"),
    
    ("Quarterly Analysis", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20Q4%20is%20green",
     "Test quarterly probability"),
]

for name, url, desc in tests:
    if test_endpoint(name, url, desc):
        results["passed"] += 1
    else:
        results["failed"] += 1

# ========== ADVANCED TIME PERIODS ==========
print("\n" + "🔶" * 50)
print("SECTION 2: ADVANCED TIME PERIOD ANALYSIS")
print("🔶" * 50)

tests = [
    ("Week of Month", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20week%202%20of%20October%20is%20green",
     "Test specific week of month"),
    
    ("Week of Year", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20week%2042%20is%20positive",
     "Test specific week of year"),
    
    ("Specific Date", f"{BASE_URL}/ask?question=What%20is%20the%20probability%20October%2015%20is%20green",
     "Test specific date probability"),
]

for name, url, desc in tests:
    if test_endpoint(name, url, desc):
        results["passed"] += 1
    else:
        results["failed"] += 1

# ========== BITCOIN CYCLE INTELLIGENCE ==========
print("\n" + "🔴" * 50)
print("SECTION 3: BITCOIN CYCLE INTELLIGENCE")
print("🔴" * 50)

tests = [
    ("Halving Information", f"{BASE_URL}/ask?question=What%20are%20the%20Bitcoin%20halving%20dates",
     "Test halving date retrieval"),
    
    ("Current Cycle", f"{BASE_URL}/ask?question=What%20cycle%20are%20we%20in%20now",
     "Test current cycle detection"),
    
    ("4-Year Cycle", f"{BASE_URL}/ask?question=What%20is%20the%204%20year%20cycle%20performance",
     "Test 4-year cycle theory analysis"),
    
    ("Pre-Halving Performance", f"{BASE_URL}/ask?question=What%20is%20the%20performance%20before%20halving",
     "Test pre-halving analysis"),
    
    ("Post-Halving Performance", f"{BASE_URL}/ask?question=What%20is%20the%20performance%20after%20halving",
     "Test post-halving analysis"),
    
    ("Bull/Bear Market", f"{BASE_URL}/ask?question=Are%20we%20in%20a%20bull%20or%20bear%20market",
     "Test market phase detection"),
]

for name, url, desc in tests:
    if test_endpoint(name, url, desc):
        results["passed"] += 1
    else:
        results["failed"] += 1

# ========== ADVANCED METRICS & RANKINGS ==========
print("\n" + "🟢" * 50)
print("SECTION 4: ADVANCED METRICS & RANKINGS")
print("🟢" * 50)

tests = [
    ("Advanced Risk Metrics", f"{BASE_URL}/ask?question=What%20are%20the%20risk%20metrics%20for%20October",
     "Test Sharpe ratio, drawdown, volatility"),
    
    ("Rank All Months", f"{BASE_URL}/ask?question=Rank%20all%20months%20by%20probability",
     "Test month ranking"),
    
    ("Rank All Days", f"{BASE_URL}/ask?question=Which%20day%20of%20the%20week%20is%20best",
     "Test day ranking"),
]

for name, url, desc in tests:
    if test_endpoint(name, url, desc):
        results["passed"] += 1
    else:
        results["failed"] += 1

# ========== DIRECT API ENDPOINTS ==========
print("\n" + "🟣" * 50)
print("SECTION 5: DIRECT API ENDPOINTS")
print("🟣" * 50)

tests = [
    ("Cycles Endpoint", f"{BASE_URL}/cycles",
     "Test direct cycles endpoint"),
    
    ("Month Rankings", f"{BASE_URL}/ranking/months",
     "Test month rankings endpoint"),
    
    ("Day Rankings", f"{BASE_URL}/ranking/days",
     "Test day rankings endpoint"),
    
    ("Advanced Month Metrics", f"{BASE_URL}/advanced/month/10",
     "Test advanced metrics for October"),
    
    ("Halving Performance Analysis", f"{BASE_URL}/cycles/halving-performance",
     "Test halving performance endpoint"),
    
    ("Proximity Analysis", f"{BASE_URL}/cycles/proximity-analysis",
     "Test halving proximity analysis"),
    
    ("Four-Year Analysis", f"{BASE_URL}/cycles/four-year-analysis",
     "Test 4-year cycle endpoint"),
    
    ("Health Check", f"{BASE_URL}/health",
     "Test API health status"),
]

for name, url, desc in tests:
    if test_endpoint(name, url, desc):
        results["passed"] += 1
    else:
        results["failed"] += 1

# ========== FINAL RESULTS ==========
print("\n" + "=" * 100)
print("TEST SUITE COMPLETE")
print("=" * 100)
print(f"\n✅ PASSED: {results['passed']}")
print(f"❌ FAILED: {results['failed']}")
print(f"📊 TOTAL: {results['passed'] + results['failed']}")
print(f"📈 SUCCESS RATE: {(results['passed'] / (results['passed'] + results['failed']) * 100):.1f}%")
print()

if results['failed'] == 0:
    print("🎉 ALL TESTS PASSED! System is ready for hedge fund deployment.")
else:
    print("⚠️  Some tests failed. Please review errors above.")

print("\n" + "=" * 100)
print("For full API documentation, visit: http://localhost:8001/")
print("For hedge fund features, see: HEDGE_FUND_FEATURES.md")
print("=" * 100)

