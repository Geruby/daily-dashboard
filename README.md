# Daily Dashboard

[![Tests](https://github.com/Geruby/daily-dashboard/actions/workflows/tests.yml/badge.svg)](https://github.com/Geruby/daily-dashboard/actions/workflows/tests.yml)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.10%20|%203.12-blue)

Daily expense tracker with a web dashboard. Built with Python, Streamlit, SQLite and Plotly.

## Features
- Add and delete expenses, grouped by category
- KPIs: total spent, daily average, top category, number of transactions
- Charts: breakdown by category, monthly trend, daily spending
- Local SQLite database, no external services

## Project structure
```
app.py                  Streamlit UI
expense_dashboard/
  database.py           Connection, schema and default categories
  repository.py         Data access (CRUD and queries)
  charts.py             Plotly figures
scripts/seed.py         Sample data loader
tests/                  Pytest suite
data/                   SQLite file (git-ignored)
```

## Getting started
```bash
python -m venv .venv
.venv\Scripts\activate        # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python scripts/seed.py        # optional: load sample data
streamlit run app.py
```

## Tests
```bash
pytest
```

## License
MIT
