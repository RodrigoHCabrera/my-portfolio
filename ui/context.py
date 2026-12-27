from domain.portfolio_repository import PortfolioRepository
from domain.market import Market


class AppContext:
    def __init__(self, market: Market, repository: PortfolioRepository):
        self.market = market
        self.repository = repository
