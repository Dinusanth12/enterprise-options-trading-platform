# Enterprise Options Trading Platform

[![ci](https://github.com/Dinusanth12/enterprise-options-trading-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/Dinusanth12/enterprise-options-trading-platform/actions/workflows/ci.yml)

An options pricing engine with a REST API and a Streamlit dashboard. It prices European and American options three ways (Black-Scholes, a binomial tree and Monte Carlo with antithetic variates), computes every Greek, and draws price and Greek surfaces across strikes and expiries. It is a learning and research project: nothing here connects to a broker or moves money.

## What is real and what is a mockup

| Part | Status |
|---|---|
| Pricing engine (`app/core/`) | Real. Black-Scholes, binomial tree and Monte Carlo, each tested against known values |
| Greeks and surfaces (`app/api/`) | Real. FastAPI endpoints for prices, Greeks, model comparison and surfaces |
| Analytics tab | Real. Calls the API for prices, Greeks and surfaces |
| Dashboard quotes | Recent prices for SPY, QQQ, IWM, GLD and TLT from Yahoo Finance through yfinance; simulated numbers if the download fails |
| Risk, Portfolio, Trading and Reports tabs | Interface mockups filled with sample data. The VaR chart and order confirmations are generated, not computed from positions |

## Run it

```bash
pip install -r requirements.txt   # the full set, including the dashboard
python start_app.py               # starts the API and the dashboard, opens the browser
```

Or start the two halves yourself:

```bash
python run_backend.py             # API on http://localhost:8000, docs at /docs
python run_enterprise_frontend.py # dashboard on http://localhost:8501
```

`docker-compose up` runs the API and the dashboard in containers.

## The API

| Endpoint | What it returns |
|---|---|
| `POST /api/v1/price` | An option price from the chosen model |
| `POST /api/v1/greeks` | Delta, gamma, theta, vega and rho |
| `GET /api/v1/greeks/{greek}` | One Greek |
| `GET /api/v1/compare` | The same option priced by all three models side by side |
| `POST /api/v1/surface/price` | A price surface over strikes and expiries |
| `POST /api/v1/surface/greek/{greek}` | A surface for one Greek |
| `GET /api/v1/health` | Service status |

Interactive documentation for every endpoint is at http://localhost:8000/docs once the API is running.

## How the models work

- **Black-Scholes** gives the closed-form price and Greeks for European options.
- **The binomial tree** steps the stock up or down over many small periods and works backward from expiry, checking at each node whether exercising early is worth more. That is what prices American options.
- **Monte Carlo** simulates thousands of price paths and averages the payoff. Each random path is paired with its mirror image (antithetic variates), which cancels much of the noise and narrows the error for the same number of paths.
- **The comparison endpoint** prices one option all three ways, so you can watch the tree and the simulation converge on the Black-Scholes value as steps and paths increase.

## Tests

```bash
pip install -r requirements-ci.txt
python -m pytest -q
```

The model tests in `app/tests/` (91 cases) check Black-Scholes against textbook values, put-call parity, the tree converging to Black-Scholes, the early-exercise premium on American puts, and the Monte Carlo estimate landing inside its error band. CI runs them on every push. `requirements-ci.txt` skips the machine learning libraries in `requirements.txt` (several GB); the tests that need them skip themselves.

## Layout

```
app/
  core/       pricing models (models.py, binomial_tree.py, monte_carlo.py)
  api/        FastAPI routes for price, greeks and surfaces
  main.py     the API app
  tests/      model tests
ui/
  enterprise_app.py   the Streamlit dashboard
  components/         one file per tab
  utils/              API client and Yahoo Finance quotes
start_app.py          starts both and opens the browser
```

## Troubleshooting

- **Port in use:** another program holds port 8000 or 8501; close it, or start the halves by hand on other ports.
- **Dashboard does not open:** go to http://localhost:8501 yourself.
- **No quotes:** Yahoo Finance may be unreachable or rate limiting; the dashboard falls back to simulated numbers and keeps working.
