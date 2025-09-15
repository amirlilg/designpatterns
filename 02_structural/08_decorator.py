# Step 1: Define a common interface that everything will use.
class Notifier:
    """The base interface for all notifiers and decorators."""
    def send(self, message: str):
        pass

# Step 2: Create the core, "concrete" component. This is our base layer.
class EmailNotifier(Notifier):
    """The simple, core object that we will decorate."""
    def send(self, message: str):
        print(f"📧 Sending Email: {message}")

# Step 3: Create the base decorator. It holds the object it's wrapping.
class BaseDecorator(Notifier):
    """
    The base decorator holds a reference to the wrapped object and makes sure
    it calls the wrapped object's 'send' method.
    """
    def __init__(self, wrapped_notifier: Notifier):
        self._wrapped = wrapped_notifier

    def send(self, message: str):
        # Delegate the call to the wrapped object.
        self._wrapped.send(message)

# Step 4: Create concrete decorators for each new feature.
class SlackDecorator(BaseDecorator):
    """This decorator adds Slack functionality."""
    def send(self, message: str):
        print(f"💬 Sending Slack message: {message}")
        # After doing its own thing, it calls the original send method
        # of the object it's wrapping.
        super().send(message)

class SmsDecorator(BaseDecorator):
    """This decorator adds SMS functionality."""
    def send(self, message: str):
        print(f"📱 Sending SMS: {message}")
        super().send(message)

# --- Now, let's use it! ---

print("## Client wants email notifications only:")
simple_notifier = EmailNotifier()
simple_notifier.send("Your server is okay.")
print("-" * 20)


print("## Client wants email AND Slack notifications:")
# 1. Start with the base email notifier.
notifier = EmailNotifier()
# 2. Wrap it with the Slack decorator.
notifier = SlackDecorator(notifier)
notifier.send("Your server is running hot!")
print("-" * 20)


print("## Client wants email, Slack, AND SMS for critical alerts:")
# 1. Start with the base email notifier.
critical_notifier = EmailNotifier()
# 2. Wrap it with Slack.
critical_notifier = SlackDecorator(critical_notifier)
# 3. Wrap it again with SMS.
critical_notifier = SmsDecorator(critical_notifier)
critical_notifier.send("CRITICAL: Your server is ON FIRE! 🔥")