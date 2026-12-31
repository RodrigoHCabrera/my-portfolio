# My Portfolio

A terminal app to manage investment portfolios, built in Python as a learning project.

The goal is to practice object-oriented programming and software design by building one project that grows step by step: from a simple terminal menu to a database, an API and real market prices.

## What it does today

- Create portfolios, deposit and withdraw cash
- Browse a market of stocks, REITs and crypto
- Buy assets: whole units for stocks and REITs, fractions for crypto
- See your position (quantity and average price) and cash on each asset
- Money uses `Decimal` instead of `float` to avoid rounding errors

## How to run

Requires Python 3.10 or newer.

```bash
git clone <repo-url>
cd my-portfolio
python3 app.py
```

Run it from inside the project folder, since the market reads `data/market_assets.json` with a path relative to it.

## Project structure

```
my-portfolio/
├── app.py                         # Entry point: starts the main menu
├── data/
│   └── market_assets.json         # Sample market data (fixed prices, and whether each asset allows fractions)
├── domain/                        # Business rules (no print or input)
│   ├── asset.py                   # Asset: name, type, current price and fraction rule, all validated
│   ├── position.py                # Position: how much you hold of one asset and its average price
│   ├── portfolio.py               # Portfolio: cash, deposits, withdrawals and buying
│   ├── portfolio_repository.py    # PortfolioRepository: creates, finds and lists portfolios
│   ├── market.py                  # Market: loads the catalog and finds assets by ticker
│   └── utils.py                   # Shared validation for amounts
└── ui/                            # Terminal screens (user input and output)
    ├── components.py              # Reusable screen pieces: messages and number input
    ├── context.py                 # AppContext: shares the repository and market with the screens
    ├── main_menu.py               # Main menu: creates the objects and runs the app
    ├── portfolio/
    │   └── portfolio_screens.py   # Create, open and manage a portfolio
    └── market/
        └── market_screens.py      # Browse the catalog, view an asset and buy it
```

Imports always go from `ui` to `domain`, never the other way around.

## Design decisions

- Business rules live in `domain/` and never use `print` or `input`, so a future API can reuse them.
- The domain raises errors with a clear message; the screens only show it.
- Portfolios are stored by a repository, so moving to SQLite only changes that class.
- A position keeps only the quantity and a weighted average price, not every order.

## Roadmap

- [x] Assets with validated type and price
- [x] Portfolios with cash, deposits and withdrawals
- [x] Market catalog loaded from JSON
- [x] Organize the code into layers (domain and ui) and a repository to manage portfolios
- [x] Buy assets (positions and average price)
- [ ] List all positions in the portfolio
- [ ] Sell assets (realized profit)
- [ ] Portfolio value and unrealized profit
- [ ] Tests with pytest
- [ ] Save data with SQLite
- [ ] REST API with FastAPI
- [ ] Real market prices
- [ ] Docker and automated tests on GitHub

## Known limitations

- Data lives in memory: everything is lost when the program closes
- Prices are fixed values from a JSON file
- The program has to be run from the project folder (the JSON path is relative)
- Portfolios are chosen by name only (choosing by number is planned)
- Positions can only be seen one asset at a time, from the asset screen (a full list is planned)
- Assets can't be sold yet
