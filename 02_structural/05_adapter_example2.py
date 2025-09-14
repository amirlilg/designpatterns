# The OLD library our application currently uses (The Target Interface)
class OldLogger:
    def log_message(self, severity: str, message: str):
        print(f"OLD LOGGER [{severity}] - {message}")


# The NEW library we want to use (The Adaptee)
# It has an interface that is incompatible with our existing code.
class NewLogger:
    def write_log(self, log_entry: dict):
        # This new logger expects a dictionary
        level = log_entry.get("level", "INFO")
        message = log_entry.get("message", "")
        print(f"NEW LOGGER ({level}): {message}")


# The Adapter Class
class LoggerAdapter:
    def __init__(self, new_logger: NewLogger):
        self._new_logger = new_logger

    def log_message(self, severity: str, message: str):
        """
        This is the adapter method. It takes the old arguments,
        translates them into the format the new logger expects,
        and calls the new logger's method.
        """
        log_entry = {
            "level": severity.upper(),
            "message": message
        }
        self._new_logger.write_log(log_entry)


def application_code(logger):
    """
    This function represents our existing application.
    It's written to work with the old logger's interface.
    """
    logger.log_message("Info", "Application has started.")
    logger.log_message("Error", "A critical error occurred!")



# --- Using the old logger (the original way) ---
print("--- Running with Old Logger ---")
old_logger = OldLogger()
application_code(old_logger)

print("\n" + "="*30 + "\n")

# --- Using the new logger via the adapter ---
# We don't change `application_code` at all!
print("--- Running with New Logger via Adapter ---")
new_logger = NewLogger()
adapted_logger = LoggerAdapter(new_logger)
application_code(adapted_logger) # We pass the adapter here