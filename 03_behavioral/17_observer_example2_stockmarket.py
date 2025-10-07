from abc import ABC, abstractmethod

# Observer interface
class Observer(ABC):
    @abstractmethod
    def update(self, stock_symbol: str, price: float):
        pass

# Subject class
class StockMarket:
    def __init__(self):
        self._observers = []
        self._stock_prices = {}

    def add_observer(self, observer: Observer):
        self._observers.append(observer)

    def remove_observer(self, observer: Observer):
        self._observers.remove(observer)

    def set_price(self, stock_symbol: str, price: float):
        self._stock_prices[stock_symbol] = price
        self._notify(stock_symbol, price)

    def _notify(self, stock_symbol: str, price: float):
        for observer in self._observers:
            observer.update(stock_symbol, price)

# Concrete Observers
class TraderApp(Observer):
    def update(self, stock_symbol: str, price: float):
        print(f"[TraderApp] {stock_symbol} price updated to {price}")

class AnalyticsService(Observer):
    def update(self, stock_symbol: str, price: float):
        print(f"[AnalyticsService] Logging {stock_symbol} price: {price}")

# Usage
market = StockMarket()

trader_app = TraderApp()
analytics_service = AnalyticsService()

market.add_observer(trader_app)
market.add_observer(analytics_service)

# Stock price changes
market.set_price("AAPL", 175.50)
market.set_price("GOOGL", 2800.00)
