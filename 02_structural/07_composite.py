import abc

# 1. The Component Interface
class FileSystemItem(abc.ABC):
    def __init__(self, name: str):
        self.name = name

    @abc.abstractmethod
    def get_size(self) -> int: # Size in kilobytes
        pass

# 2. The Leaf
class File(FileSystemItem):
    def __init__(self, name: str, size: int):
        super().__init__(name)
        self._size = size

    def get_size(self) -> int:
        print(f"'{self.name}' size: {self._size} KB")
        return self._size

# 3. The Composite
class Folder(FileSystemItem):
    def __init__(self, name: str):
        super().__init__(name)
        self._children = []

    def add(self, item: FileSystemItem):
        self._children.append(item)

    def get_size(self) -> int:
        total_size = 0
        print(f"--- Calculating size of folder '{self.name}' ---")
        for child in self._children:
            total_size += child.get_size()
        print(f"--- Total for folder '{self.name}': {total_size} KB ---")
        return total_size

# Client Code
# The client can treat files and folders uniformly.
root = Folder("root")
docs = Folder("Documents")
photo1 = File("photo1.jpg", 150)
photo2 = File("photo2.png", 200)
resume = File("resume.docx", 50)

docs.add(resume)
root.add(docs)
root.add(photo1)
root.add(photo2)

# This function works on ANY FileSystemItem, leaf or composite!
def print_total_size(item: FileSystemItem):
    print(f"\nFinal calculated size for '{item.name}' is {item.get_size()} KB.")

print_total_size(resume) # Works on a single file
print_total_size(root)   # Works on a whole tree
print_total_size(docs)