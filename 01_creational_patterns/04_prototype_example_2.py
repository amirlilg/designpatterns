import copy

class Author:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return self.name

class Document:
    def __init__(self, title, authors):
        self.title = title
        self.authors = authors # A list of Author objects

    # No need to implement __copy__ and __deepcopy__ unless we want
    # custom behavior. Python's defaults work fine here.

# --- Setup ---
# Create some author objects
author1 = Author("Alice")
author2 = Author("Bob")

# Create the original document prototype
original_doc = Document("A Guide to Python", [author1, author2])

# --- Shallow Copy ---
shallow_copied_doc = copy.copy(original_doc)

print(f"Original doc title: '{original_doc.title}'")
print(f"Shallow copy title: '{shallow_copied_doc.title}'\n")

# Now, let's change an author's name in the shallow copy's list
print("Changing author 'Alice' to 'Alicia' in the shallow copy...")
shallow_copied_doc.authors[0].name = "Alicia"

print(f"Original doc authors: {original_doc.authors}")
print(f"Shallow copy authors: {shallow_copied_doc.authors}")
print("^^ Notice: The original document's author list was also changed!\n")


# --- Deep Copy ---
# Reset the author's name for a clean test
author1.name = "Alice"

deep_copied_doc = copy.deepcopy(original_doc)

print("Changing author 'Alice' to 'Alicia' in the deep copy...")
deep_copied_doc.authors[0].name = "Alicia"

print(f"Original doc authors: {original_doc.authors}")
print(f"Deep copy authors: {deep_copied_doc.authors}")
print("^^ Notice: The original document is now completely unaffected.")