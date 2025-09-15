# Flyweight, AKA Cache

import psutil
import os
import random
import gc

# --- Utility to measure memory ---
def get_memory_usage_mb():
    process = psutil.Process(os.getpid())
    return process.memory_info().rss / (1024 * 1024)

# --- Define some constant tree properties to choose from ---
# NOW, the texture is a large list of data that Python won't share automatically.
TREE_TYPES_DATA = {
    "Oak":   ("Green", [random.random() for _ in range(500)]),
    "Pine":  ("Dark Green", [random.random() for _ in range(500)]),
    "Birch": ("Light Green", [random.random() for _ in range(500)]),
    "Maple": ("Red", [random.random() for _ in range(500)])
}
TREE_NAMES = list(TREE_TYPES_DATA.keys())
NUM_TREES_TO_CREATE = 1_000_000 # Reduced for speed, but still effective

# --- Version 1: The Non-Flyweight (High Memory) Approach ---
class HeavyTree:
    """This will now be VERY heavy because the texture_data list is duplicated."""
    def __init__(self, x, y, name, color, texture_data):
        self.x = x
        self.y = y
        self.name = name
        self.color = color
        # Every single tree object gets its OWN COPY of the large list.
        self.texture_data = texture_data

def run_non_flyweight():
    print("--- Running Non-Flyweight Test (with large objects) ---")
    forest = []
    for _ in range(NUM_TREES_TO_CREATE):
        name = random.choice(TREE_NAMES)
        color, texture_data = TREE_TYPES_DATA[name]
        # We create a new tree with a new copy of the texture data
        tree = HeavyTree(random.randint(0, 1000), random.randint(0, 1000), name, color, list(texture_data))
        forest.append(tree)
    return forest

# --- Version 2: The Flyweight (Low Memory) Approach ---
class TreeType: # The Flyweight
    def __init__(self, name, color, texture_data):
        self.name = name
        self.color = color
        self.texture_data = texture_data # The large data is stored here, ONCE.

class TreeFactory: # The Flyweight Factory
    _tree_types = {}
    @classmethod
    def get_tree_type(cls, name, color, texture_data):
        key = name # Simplified key for this example
        if key not in cls._tree_types:
            # The large texture_data is passed in and stored only when a new type is created.
            cls._tree_types[key] = TreeType(name, color, texture_data)
        return cls._tree_types[key]

class Tree: # The Context
    def __init__(self, x, y, tree_type):
        self.x = x
        self.y = y
        self.tree_type = tree_type # Reference to the shared flyweight

def run_flyweight():
    print("\n--- Running Flyweight Test (with large objects) ---")
    forest = []
    for _ in range(NUM_TREES_TO_CREATE):
        name = random.choice(TREE_NAMES)
        color, texture_data = TREE_TYPES_DATA[name]
        # The factory ensures the TreeType (with its large list) is created only 4 times.
        tree_type = TreeFactory.get_tree_type(name, color, texture_data)
        tree = Tree(random.randint(0, 1000), random.randint(0, 1000), tree_type)
        forest.append(tree)
    return forest

# --- Main Execution ---
if __name__ == "__main__":
    mem_before = get_memory_usage_mb()
    print(f"Initial memory usage: {mem_before:.2f} MB")

    non_flyweight_forest = run_non_flyweight()
    mem_after_non_flyweight = get_memory_usage_mb()
    print(f"Memory after Non-Flyweight: {mem_after_non_flyweight:.2f} MB")
    non_flyweight_mem_used = mem_after_non_flyweight - mem_before
    print(f"Memory used by Non-Flyweight objects: {non_flyweight_mem_used:.2f} MB")
    
    del non_flyweight_forest
    gc.collect()
    mem_after_cleanup = get_memory_usage_mb()
    print(f"\nMemory after cleanup: {mem_after_cleanup:.2f} MB")
    
    flyweight_forest = run_flyweight()
    mem_after_flyweight = get_memory_usage_mb()
    print(f"Memory after Flyweight: {mem_after_flyweight:.2f} MB")
    flyweight_mem_used = mem_after_flyweight - mem_after_cleanup
    print(f"Memory used by Flyweight objects: {flyweight_mem_used:.2f} MB")
    
    if flyweight_mem_used > 1: # Avoid division by zero
        diff = non_flyweight_mem_used / flyweight_mem_used
        print(f"\n--- Result ---")
        print(f"The Non-Flyweight approach used ~{diff:.1f} times more memory.")