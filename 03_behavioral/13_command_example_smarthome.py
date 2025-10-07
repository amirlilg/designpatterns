import time
from abc import ABC, abstractmethod

# ----- Receiver -----
class Light:
    def turn_on(self):
        print("Light turned ON")

    def turn_off(self):
        print("Light turned OFF")

# ----- Command Interface -----
class Command(ABC):
    @abstractmethod
    def execute(self): pass

# ----- Concrete Commands -----
class TurnOnCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_on()

class TurnOffCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_off()

# ----- Invoker -----
class SmartHomeController:
    def __init__(self):
        self.queue = []

    def add_command(self, command : Command):
        self.queue.append(command)

    def run(self):
        for cmd in self.queue:
            cmd.execute()
            time.sleep(1)  # simulate delay
        self.queue.clear()

# ----- Client -----
light = Light()
controller = SmartHomeController()

controller.add_command(TurnOnCommand(light))
controller.add_command(TurnOffCommand(light))

controller.run()
