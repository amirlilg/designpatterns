from abc import ABC, abstractmethod
from typing import List, Dict

# The Handler Interface remains the same, but we'll manage children
class ExpenseHandler(ABC):
    def __init__(self):
        # A handler can now have multiple successors (children)
        self._successors: List[ExpenseHandler] = []

    def add_successor(self, successor):
        self._successors.append(successor)

    @abstractmethod
    def handle(self, expense: Dict):
        # The default behavior is to try passing to all successors
        for successor in self._successors:
            if successor.handle(expense):
                return True # Stop if any successor handles it
        return False # Return False if no one handled it

# --- Concrete Handlers ---
class Employee(ExpenseHandler):
    """The starting point of the chain. Does not handle, only submits."""
    def handle(self, expense: Dict):
        print(f"Submitting expense: ${expense['amount']} for '{expense['description']}'")
        return super().handle(expense)

class Manager(ExpenseHandler):
    """A branching handler. Approves small amounts, otherwise routes by type."""
    def handle(self, expense: Dict):
        if expense['amount'] <= 500:
            print(f"Manager: Approved expense '{expense['description']}' for ${expense['amount']}.")
            return True # Request handled, chain stops here.
        else:
            print(f"Manager: Expense > $500. Routing to appropriate department...")
            # Let the default logic pass it to successors (Finance, HR)
            return super().handle(expense)

class FinanceDepartment(ExpenseHandler):
    """A leaf handler. Handles financial requests like hardware/software."""
    def handle(self, expense: Dict):
        if expense['type'] == 'finance':
            print(f"Finance Dept: Approved expense '{expense['description']}' for ${expense['amount']}.")
            return True
        return False # Can't handle, and has no successors

class HRDepartment(ExpenseHandler):
    """A leaf handler. Handles HR requests like training."""
    def handle(self, expense: Dict):
        if expense['type'] == 'hr':
            print(f"HR Dept: Approved training expense '{expense['description']}' for ${expense['amount']}.")
            return True
        return False

# --- Client Code: Build the Tree Structure ---
#      Employee
#         |
#      Manager
#       /     \
#    Finance   HR

employee = Employee()
manager = Manager()
finance = FinanceDepartment()
hr = HRDepartment()

# Build the tree
manager.add_successor(finance)
manager.add_successor(hr)
employee.add_successor(manager)

# --- Process different expenses ---
expenses = [
    {'amount': 300,  'description': 'Office supplies', 'type': 'finance'},
    {'amount': 1500, 'description': 'New laptop', 'type': 'finance'},
    {'amount': 800,  'description': 'Developer conference ticket', 'type': 'hr'}
]

for exp in expenses:
    print("-" * 30)
    was_handled = employee.handle(exp)
    if not was_handled:
        print(f"Expense for '{exp['description']}' could not be approved by any department.")