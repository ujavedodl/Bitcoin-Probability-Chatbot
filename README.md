# Bitcoin Probability ChatBot 🤖

An intelligent chatbot that analyzes Bitcoin historical data to answer probability questions about future price movements.

## Features

- **Monthly Analysis**: Check the probability of any month being positive
- **Second Half Analysis**: Probability of the second half of any month being green
- **Day of Week Analysis**: See which days of the week historically perform best
- **Yearly Analysis**: Overall yearly performance probabilities
- **Quarterly Analysis**: Q1, Q2, Q3, Q4 performance statistics
- **Current Performance**: Check current month's performance

## Installation

1. **Create virtual environment**:
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Setup environment variables**:
Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_openai_api_key_here
```

4. **Run the server**:
```bash
uvicorn app.main:app --reload --port 8001
```

## API Endpoints

### GET /
Returns welcome message and usage examples

### GET /ask?question=<your_question>
Ask probability questions about Bitcoin

## Example Queries

- `What is the probability October is green?`
- `What is the probability the second half of December is positive?`
- `What is the probability Monday is green?`
- `What is the probability next year is positive?`
- `What is the probability Q4 is green?`
- `How is this month performing?`

## Project Structure

```
Probability ChatBot/
├── app/
│   ├── main.py           # FastAPI application
│   ├── analytics.py      # Data analysis functions
│   ├── llm.py           # OpenAI integration
│   └── query_parser.py  # Query understanding
├── data/
│   └── BTC_Historical_Data.csv  # Bitcoin minute-by-minute data
├── venv/                # Virtual environment
├── requirements.txt     # Dependencies
├── .env                # Environment variables (create this)
└── README.md           # This file
```

## Data Source

The chatbot uses minute-by-minute Bitcoin historical data from 2012 to present, calculating returns based on:
- First open price of the period
- Last close price of the period
- Return = (Last Close - First Open) / First Open

## Tech Stack

- **FastAPI**: Modern web framework
- **Pandas**: Data analysis
- **OpenAI GPT-4**: Natural language generation
- **Python 3.10+**

## License

MIT License

