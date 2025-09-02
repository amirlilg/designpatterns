from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List

# --- 1. The Strategy Interface ---
# Declares a method for a specific algorithm.

class RoutingStrategy(ABC):
    """
    The Strategy interface declares operations common to all supported versions
    of some algorithm.
    """
    @abstractmethod
    def build_route(self, start: str, end: str) -> str:
        pass

# --- 2. Concrete Strategies ---
# Implement the algorithm using the Strategy interface.

class DrivingStrategy(RoutingStrategy):
    def build_route(self, start: str, end: str) -> str:
        return f"Route built for DRIVING from {start} to {end} via highways."

class WalkingStrategy(RoutingStrategy):
    def build_route(self, start: str, end: str) -> str:
        return f"Route built for WALKING from {start} to {end} via sidewalks and parks."

class PublicTransportStrategy(RoutingStrategy):
    def build_route(self, start: str, end: str) -> str:
        return f"Route built for PUBLIC TRANSPORT from {start} to {end} via bus and train lines."

# --- 3. The Context ---
# Maintains a reference to a Strategy object and uses it.

class Navigator:
    """
    The Context defines the interface of interest to clients. It maintains a
    reference to one of the strategy objects. The Context does not know the
    concrete class of a strategy. It should work with all strategies via the
    Strategy interface.
    """
    def __init__(self, strategy: RoutingStrategy) -> None:
        self._strategy = strategy

    @property
    def strategy(self) -> RoutingStrategy:
        """The Context allows replacing a Strategy object at runtime."""
        return self._strategy

    @strategy.setter
    def strategy(self, strategy: RoutingStrategy) -> None:
        self._strategy = strategy

    def find_route(self, start: str, end: str) -> None:
        """
        The Context delegates some work to the Strategy object instead of
        implementing multiple versions of the algorithm on its own.
        """
        print("Navigator: Finding route using the configured strategy.")
        result = self._strategy.build_route(start, end)
        print(result)


if __name__ == "__main__":
    # The client code picks a concrete strategy and passes it to the context.
    # The client should be aware of the differences between strategies in order
    # to make the right choice.

    print("Client: Starting with the default driving strategy.")
    navigator = Navigator(DrivingStrategy())
    navigator.find_route("Home", "Work")
    print()

    print("Client: It's a nice day, let's try walking.")
    navigator.strategy = WalkingStrategy()
    navigator.find_route("Work", "Park")
    print()

    print("Client: Now I need to get home using public transport.")
    navigator.strategy = PublicTransportStrategy()
    navigator.find_route("Park", "Home")
