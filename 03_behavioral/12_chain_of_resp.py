from abc import ABC, abstractmethod

# The Handler Interface (or an abstract base class)
class Handler(ABC):
    def __init__(self):
        self._next_handler = None

    def set_next(self, handler):
        self._next_handler = handler
        return handler # Allows for convenient chaining: h1.set_next(h2).set_next(h3)

    @abstractmethod
    def handle(self, request):
        if self._next_handler:
            return self._next_handler.handle(request)
        return "Request could not be handled."

# --- Concrete Handlers ---
class Level1Support(Handler):
    """Handles basic, low-priority requests."""
    def handle(self, request):
        if request['priority'] == 'low':
            return f"Level 1 Support: Handled ticket '{request['id']}' (password reset)."
        else:
            print("Level 1 Support: Cannot handle. Passing to Level 2.")
            return super().handle(request)

class Level2Support(Handler):
    """Handles medium-priority technical issues."""
    def handle(self, request):
        if request['priority'] == 'medium':
            return f"Level 2 Support: Handled ticket '{request['id']}' (software installation)."
        else:
            print("Level 2 Support: Cannot handle. Passing to Level 3.")
            return super().handle(request)

class Level3Support(Handler):
    """Handles high-priority engineering problems."""
    def handle(self, request):
        if request['priority'] == 'high':
            return f"Level 3 Support: Handled ticket '{request['id']}' (server outage)."
        else:
            print("Level 3 Support: Cannot handle.")
            return super().handle(request)

# --- Client Code ---
# 1. Create the handlers
l1_support = Level1Support()
l2_support = Level2Support()
l3_support = Level3Support()

# 2. Build the chain
l1_support.set_next(l2_support).set_next(l3_support)

# 3. Create some support tickets (requests)
tickets = [
    {'id': 'T101', 'priority': 'high', 'issue': 'Server is down'},
    {'id': 'T102', 'priority': 'low', 'issue': 'Forgot my password'},
    {'id': 'T103', 'priority': 'medium', 'issue': 'Cannot install software'}
]

# 4. Process the tickets by sending them to the start of the chain
for ticket in tickets:
    print(f"\nProcessing ticket: {ticket['id']}")
    result = l1_support.handle(ticket)
    print(result)