from abc import ABC, abstractmethod

# --- 1. The Product Interface ---
# Declares the interface for the objects the factory method creates.

class Transport(ABC):
    """
    The Transport interface declares an operation that all concrete products
    must implement.
    """
    @abstractmethod
    def deliver(self) -> str:
        pass

# --- 2. Concrete Products ---
# Provide various implementations of the Product interface.

class Truck(Transport):
    """Concrete Product: A truck delivers by land in a box."""
    def deliver(self) -> str:
        return "{Result of the Truck delivery}"

class Ship(Transport):
    """Concrete Product: A ship delivers by sea in a container."""
    def deliver(self) -> str:
        return "{Result of the Ship delivery}"

# --- 3. The Creator Class (Abstract) ---
# Declares the factory method that returns a Product object.

class Logistics(ABC):
    """
    The Creator class declares the factory method that is supposed to return an
    object of a Transport class. The Creator's subclasses usually provide the
    implementation of this method.
    """

    @abstractmethod
    def create_transport(self) -> Transport:
        """
        This is the core factory method. Note that the Creator may also provide
        some default implementation of the factory method.
        """
        pass

    def plan_delivery(self) -> str:
        """
        The Creator's primary responsibility is not creating products. It
        usually contains some core business logic that relies on Product
        objects, returned by the factory method. Subclasses can indirectly
        change that business logic by overriding the factory method and
        returning a different type of product from it.
        """
        # Call the factory method to create a Product object.
        transport = self.create_transport()

        # Now, use the product.
        result = f"Creator: The same creator's code has just worked with {transport.deliver()}"
        return result

# --- 4. Concrete Creators ---
# Override the factory method to change the resulting product's type.

class RoadLogistics(Logistics):
    """
    Concrete Creators override the factory method in order to change the
    resulting product's type.
    """
    def create_transport(self) -> Transport:
        return Truck()

class SeaLogistics(Logistics):
    """
    Concrete Creators override the factory method in order to change the
    resulting product's type.
    """
    def create_transport(self) -> Transport:
        return Ship()

# --- Client Code ---
def client_code(creator: Logistics) -> None:
    """
    The client code works with an instance of a concrete creator, albeit through
    its base interface. As long as the client keeps working with the creator
    via the base interface, you can pass it any creator's subclass.
    """
    print("Client: I'm not aware of the creator's class, but it still works.")
    print(creator.plan_delivery())


if __name__ == "__main__":
    print("App: Launched with the RoadLogistics.")
    client_code(RoadLogistics())
    print("")

    print("App: Launched with the SeaLogistics.")
    client_code(SeaLogistics())
