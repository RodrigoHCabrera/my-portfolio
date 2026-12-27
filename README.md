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

Run it from inside the project folder, since the market reads `data/market_assets.json` with a path relative to it.

## Project structure

```
my-portfolio/
├── app.py                         # Entry point: starts the main menu
├── data/
│   └── market_assets.json         # Sample market data (fixed prices for now)
├── domain/                        # Business rules (no print or input)
│   ├── asset.py                   # Asset: name, type and current price, all validated
│   ├── portfolio.py               # Portfolio: cash, deposits and withdrawals
│   ├── portfolio_repository.py    # PortfolioRepository: creates, finds and lists portfolios
│   ├── market.py                  # Market: loads the catalog and finds assets by ticker
│   └── utils.py                   # Shared validation for amounts
└── ui/                            # Terminal screens (user input and output)
    ├── context.py                 # AppContext: shares the repository and market with the screens
    ├── main_menu.py               # Main menu: creates the objects and runs the app
    ├── portfolio/
    │   └── portfolio_screens.py   # Create, open and manage a portfolio
    └── market/
        └── market_screens.py      # Browse the catalog and view an asset
```

Imports always go from `ui` to `domain`, never the other way around.

## Design decisions

- **The domain is separate from the interface.** Business rules live in `domain/` and never use `print` or `input`. The terminal screens live in `ui/`. This way a future API (or any other interface) can reuse the same rules without changing them.
- **Classes validate and raise errors; the screens catch them and show a message.** The domain says that something went wrong; the interface decides how to show it.
- **Portfolios are managed by a repository.** `PortfolioRepository` stores the portfolios and owns the rules for creating and finding them (no empty or duplicate names). When the project moves to SQLite, only this class will need to change.
- **Shared objects are passed in, not created inside the screens.** The repository and the market are created once in the main menu and passed to the screens through `AppContext` (dependency injection). Each screen shows in its parameters what it depends on, and tests can pass in test objects.
- **A single `Asset` class with a `type` attribute** instead of one subclass per asset type, because all types behave the same for now. If a type needs its own rules, it will move to inheritance.
- **The current price lives in `Asset`.** The price you paid (average price) will live in the portfolio, because it belongs to you, not to the asset.
- **The market loads its catalog into a dictionary** keyed by ticker, so each lookup is direct instead of searching a list.

## Roadmap

- [x] Assets with validated type and price
- [x] Portfolios with cash, deposits and withdrawals
- [x] Market catalog loaded from JSON
- [x] Organize the code into layers (domain and ui) and a repository to manage portfolios
- [ ] Buy assets (positions and average price)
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
