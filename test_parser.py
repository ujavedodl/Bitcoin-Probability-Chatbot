#!/usr/bin/env python3

import sys
sys.path.append('.')

from app.query_parser import parse_query

def test_question(question):
    print(f"\nTesting: '{question}'")
    result = parse_query(question)
    print(f"Result: {result}")

# Test cases
test_question("rank months")
test_question("best months") 
test_question("worst months")
test_question("Which months give most negative returns?")
test_question("What are the worst performing months?")

# Test the lowercase version
q = "Which months give most negative returns?".lower()
print(f"\nLowercase question: '{q}'")
print(f"Contains 'most negative': {'most negative' in q}")
print(f"Contains 'give most': {'give most' in q}")
print(f"Contains 'months': {'months' in q}")

# Test conditions manually
conditions = [
    'rank' in q,
    'best' in q, 
    'worst' in q,
    'compare' in q,
    'most negative' in q,
    'most positive' in q,
    'highest' in q,
    'lowest' in q,
    'give most' in q,
    'perform' in q,
    'performance' in q
]
print(f"All conditions: {conditions}")
print(f"Any condition true: {any(conditions)}")


