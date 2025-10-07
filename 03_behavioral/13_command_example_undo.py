from abc import ABC, abstractmethod

# ----- Command Interface -----
class Command(ABC):
    @abstractmethod
    def execute(self): pass

    @abstractmethod
    def undo(self): pass

# ----- Receiver -----
class TextEditor:
    def __init__(self):
        self.text = ""

    def add_text(self, text):
        self.text += text

    def remove_text(self, length):
        self.text = self.text[:-length]

# ----- Concrete Command -----
class AddTextCommand(Command):
    def __init__(self, editor, text):
        self.editor = editor
        self.text = text

    def execute(self):
        self.editor.add_text(self.text)

    def undo(self):
        self.editor.remove_text(len(self.text))

# ----- Invoker -----
class EditorInvoker:
    def __init__(self):
        self.history = []

    def execute_command(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if self.history:
            command = self.history.pop()
            command.undo()

# ----- Client -----
editor = TextEditor()
invoker = EditorInvoker()

cmd1 = AddTextCommand(editor, "Hello ")
cmd2 = AddTextCommand(editor, "World!")

invoker.execute_command(cmd1)
invoker.execute_command(cmd2)
print(editor.text)  # Hello World!

invoker.undo_last()
print(editor.text)  # Hello
