# My Portfolio

A terminal app to manage investment portfolios, built in Python as a learning project.

The goal is to practice object-oriented programming and software design by building one project that grows step by step: from a simple terminal menu to a database, an API and real market prices.

## What it does today

- Create portfolios and open them by name
- Deposit and withdraw cash, with validation (no zero, negative or infinite amounts, no withdrawing more than you have)
- Browse a market catalog of assets (stocks, REITs and crypto) with their current prices
- Money is handled with `Decimal` instead of `float` to avoid rounding errors

## How to run

Requires Python 3.10 or newer.

```bash
git clone <repo-url>
cd my-portfolio
python3 app.py
```

Run it from inside the project folder, since the market reads `market_assets.json` from there.

## Project structure

| File | What it does |
|---|---|
| `app.py` | Terminal menus (user input and output) |
| `portfolio.py` | `Portfolio`: cash, deposits and withdrawals |
| `asset.py` | `Asset`: name, type and current price, all validated |
| `market.py` | `Market`: loads the asset catalog and finds assets by ticker |
| `market_assets.json` | Sample market data (fixed prices for now) |

## Design decisions

- **Business rules live in the classes, not in the menus.** Classes validate and raise errors; the menus catch them and show a message. Classes never use `print` or `input`.
- **A single `Asset` class with a `type` attribute** instead of one subclass per asset type, because all types behave the same for now. If a type needs its own rules, it will move to inheritance.
- **The current price lives in `Asset`.** The price you paid (average price) will live in the portfolio, because it belongs to you, not to the asset.
- **The market loads its catalog into a dictionary** keyed by ticker, so each lookup is direct instead of searching a list.

## Roadmap

- [x] Assets with validated type and price
- [x] Portfolios with cash, deposits and withdrawals
- [x] Market catalog loaded from JSON
- [ ] Buy assets (positions and average price)
- [ ] Sell assets (realized profit)
- [ ] Portfolio value and unrealized profit
- [ ] Tests with pytest
- [ ] Organize the code into folders and a class to manage portfolios
- [ ] Save data with SQLite
- [ ] REST API with FastAPI
- [ ] Real market prices
- [ ] Docker and automated tests on GitHub

## Known limitations

- Data lives in memory: everything is lost when the program closes
- Prices are fixed values from a JSON file
- Portfolios are chosen by name only (choosing by number is planned)
