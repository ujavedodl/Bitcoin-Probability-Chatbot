"""
Test script to demonstrate the Bitcoin Probability ChatBot capabilities
Run the server first: uvicorn app.main:app --reload --port 8001
Then run this script: python test_queries.py
"""

import requests

BASE_URL = "http://localhost:8001"

# Test queries
test_questions = [
    "What is the probability October is green?",
    "What is the probability the second half of October is positive?",
    "What is the probability Monday is green?",
    "What is the probability next year is positive?",
    "What is the probability Q4 is green?",
    "What is the probability December is positive?",
    "What is the probability Friday is green?",
    "What is the probability Q1 is positive?",
]

def test_chatbot():
    print("=" * 80)
    print("Bitcoin Probability ChatBot - Testing")
    print("=" * 80)
    print()
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i}. Question: {question}")
        print("-" * 80)
        
        try:
            response = requests.get(f"{BASE_URL}/ask", params={"question": question})
            
            if response.status_code == 200:
                result = response.json()
                
                if "error" in result:
                    print(f"❌ Error: {result['error']}")
                else:
                    print(f"✅ Answer: {result['answer']}")
                    print(f"\n📊 Data: {result['data']}")
            else:
                print(f"❌ HTTP Error: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("❌ Server not running. Please start the server first:")
            print("   uvicorn app.main:app --reload --port 8001")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")
    
    print("\n" + "=" * 80)
    print("Testing complete!")
    print("=" * 80)

if __name__ == "__main__":
    test_chatbot()

