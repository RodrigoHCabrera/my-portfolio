from domain.portfolio import Portfolio


class PortfolioRepository:
    def __init__(self):
        self.portfolios = {}

    def create_portfolio(self, portfolio_name):

        portfolio_name = portfolio_name.strip()

        if not portfolio_name:
            raise ValueError("Invalid portfolio name: it can't be empty.")

        elif portfolio_name not in self.portfolios:
            self.portfolios[portfolio_name] = Portfolio(name=portfolio_name)
            return self.portfolios[portfolio_name]

        else:
            raise ValueError(f"A portfolio named '{portfolio_name}' already exists.")

    def open_portfolio(self, portfolio_name):

        if not self.portfolios:
            raise ValueError("The list of portfolios is empty, create a new one!")

        portfolio_name = portfolio_name.strip()

        if portfolio_name not in self.portfolios:
            raise ValueError(f"Portfolio '{portfolio_name}' not found.")
        else:
            portfolio = self.portfolios[portfolio_name]
            return portfolio

    def list_portfolios(self):
        portfolio_names = list(self.portfolios)
        return portfolio_names
