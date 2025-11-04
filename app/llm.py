from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_answer(question: str, data: dict):
    prompt = f"""
You are a Bitcoin analyst chatbot specializing in probability analysis and historical performance.
User asked: "{question}"

Use the data below to answer with probabilities, historical reasoning, and insights about both positive and negative returns.

Data: {data}

For ranking questions, explain both the best and worst performers, including negative returns.
For negative return questions, highlight months/periods with low probability or negative average gains.

Respond with:
- Clear probability statements
- Historical context and patterns
- Both positive and negative performance insights
- Specific data points (years, percentages, etc.)

Example responses:
- "Based on historical data, [Month] has a [X]% probability of being positive with an average return of [Y]%"
- "The worst performing months are [list], with [Month] showing negative average returns of [X]%"
- "Historically, BTC was positive in [Y] out of [Z] years for [period]"
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()
