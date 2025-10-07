import asyncio
from abc import ABC, abstractmethod
from random import randrange

class Observer(ABC):
    @abstractmethod
    async def update(self, state: int):
        pass

class Subject:
    def __init__(self):
        self._observers: list[Observer] = []
        self._state: int = None

    def attach(self, observer: Observer):
        self._observers.append(observer)

    def detach(self, observer: Observer):
        self._observers.remove(observer)

    async def notify(self):
        # Notify all observers asynchronously
        await asyncio.gather(*(observer.update(self._state) for observer in self._observers))

    async def change_state(self):
        self._state = randrange(0, 10)
        print(f"\nSubject: New state = {self._state}")
        await self.notify()

class ConcreteObserverA(Observer):
    async def update(self, state: int):
        await asyncio.sleep(0.1)  # simulate I/O or heavy processing
        if state < 3:
            print(f"ConcreteObserverA: Reacted to state {state}")

class ConcreteObserverB(Observer):
    async def update(self, state: int):
        await asyncio.sleep(0.1)
        if state >= 2:
            print(f"ConcreteObserverB: Reacted to state {state}")

# Usage
async def main():
    subject = Subject()
    subject.attach(ConcreteObserverA())
    subject.attach(ConcreteObserverB())

    for _ in range(5):
        await subject.change_state()
        await asyncio.sleep(0.5)

asyncio.run(main())
