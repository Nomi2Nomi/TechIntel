# TechIntel

A multi-agent system that collects stock data and news for a company and writes a short investment memo. Built with CrewAI and the OpenAI API.

## How it works

Three agents run in sequence, and each one receives the result of the previous step:

| Agent | Task | Tools |
|---|---|---|
| Data Ingestion Specialist | Collects closing prices for the last month and the latest news | Yahoo Finance, DuckDuckGo search |
| Investment Analyst | Identifies the trend, news sentiment and key risks | – |
| Report Writer | Writes the memo and builds a price chart | Yahoo Finance, DuckDuckGo search, matplotlib |

The output is `report.md` and `chart.png`. See [report.md](report.md) for an example on NVDA.

## Tech stack

Python 3.11, CrewAI, OpenAI API (`gpt-4o-mini`), yfinance, duckduckgo-search, matplotlib

## Setup

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then add your OpenAI API key
python main.py
```

The company is set by the `ticker` variable in `main.py` (default: `NVDA`).

## Project structure

```
agents.py   agent roles and goals
tasks.py    task descriptions and expected outputs
tools.py    price, news and chart tools
main.py     builds the crew and runs it
```

## Limitations

- The ticker is set in code, not passed as an argument.
- Conclusions come from a language model and are not checked automatically.
- There are no automated tests yet.

This is a learning project, not financial advice.
