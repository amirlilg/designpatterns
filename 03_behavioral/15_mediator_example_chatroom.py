from __future__ import annotations
from abc import ABC, abstractmethod

# Mediator interface
class ChatMediator(ABC):
    @abstractmethod
    def send_message(self, message: str, sender: User) -> None:
        pass

    @abstractmethod
    def register_user(self, user: User) -> None:
        pass


# Concrete Mediator
class ChatRoom(ChatMediator):
    def __init__(self):
        self._users: list[User] = []

    def register_user(self, user: User) -> None:
        self._users.append(user)
        user.mediator = self

    def send_message(self, message: str, sender: User) -> None:
        for user in self._users:
            if user != sender:
                user.receive(message, sender.name)


# Base Component
class User:
    def __init__(self, name: str):
        self.name = name
        self.mediator: ChatMediator | None = None

    def send(self, message: str) -> None:
        print(f"{self.name} sends: {message}")
        if self.mediator:
            self.mediator.send_message(message, self)

    def receive(self, message: str, sender_name: str) -> None:
        print(f"{self.name} receives from {sender_name}: {message}")


# Client Code
if __name__ == "__main__":
    chat_room = ChatRoom()

    user1 = User("Alice")
    user2 = User("Bob")
    user3 = User("Charlie")

    chat_room.register_user(user1)
    chat_room.register_user(user2)
    chat_room.register_user(user3)

    user1.send("Hi everyone!")
    user2.send("Hey Alice!")
