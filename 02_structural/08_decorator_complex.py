import time

# The interface now accepts **kwargs
class Notifier:
    def send(self, message: str, **kwargs):
        pass

# The base component also accepts and ignores **kwargs
class EmailNotifier(Notifier):
    def send(self, message: str, **kwargs):
        print(f"📧 Sending Email: {message}")

# The base decorator must pass **kwargs down the chain
class BaseDecorator(Notifier):
    def __init__(self, wrapped_notifier: Notifier):
        self._wrapped = wrapped_notifier

    def send(self, message: str, **kwargs):
        self._wrapped.send(message, **kwargs)

# The standard Slack decorator also passes **kwargs along
class SlackDecorator(BaseDecorator):
    def send(self, message: str, **kwargs):
        print(f"💬 Sending Slack message: {message}")
        super().send(message, **kwargs)

class SmsDecorator(BaseDecorator):
    """
    This decorator adds SMS functionality AND handles a special 'delay' argument.
    """
    def send(self, message: str, **kwargs):
        # Look for our specific argument. Use .pop() to get it and remove it
        # from kwargs so it's not passed down unnecessarily.
        # Provide a default value of 0 if it's not found.
        delay_seconds = kwargs.pop('delay', 0)

        if delay_seconds > 0:
            print(f"🕒 Waiting for {delay_seconds} second(s) before sending SMS...")
            time.sleep(delay_seconds)

        print(f"📱 Sending SMS: {message}")

        # Call the parent's send method, passing along the original message
        # and any remaining kwargs that this decorator didn't use.
        super().send(message, **kwargs)


# Create our stack of notifiers
notifier = EmailNotifier()
notifier = SlackDecorator(notifier)
notifier = SmsDecorator(notifier)

# Send a critical alert with a 3-second delay for the SMS
print("Sending a critical alert...")
notifier.send("CRITICAL: Server is down!", delay=3)