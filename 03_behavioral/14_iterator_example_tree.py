from __future__ import annotations
from collections.abc import Iterable, Iterator
from typing import Any, List
from collections import deque

class TreeNode:
    def __init__(self, value: Any):
        self.value = value
        self.children: List[TreeNode] = []

    def add_child(self, node: TreeNode) -> None:
        if node not in self.children: 
            self.children.append(node)

class Tree(Iterable):
    def __init__(self, root: TreeNode):
        self.root = root

    def __iter__(self):
        return TreeDFSIterator(self.root)

    def dfs_iterator(self) -> TreeDFSIterator:
        return TreeDFSIterator(self.root)

    def bfs_iterator(self) -> TreeBFSIterator:
        return TreeBFSIterator(self.root)


class TreeDFSIterator(Iterator):
    def __init__(self, root: TreeNode):
        self.stack = [root]

    def __iter__(self):
        return self

    def __next__(self) -> Any:
        if not self.stack:
            raise StopIteration
        node = self.stack.pop()
        # Add children in reverse order to visit left-to-right
        self.stack.extend(reversed(node.children))
        return node.value

class TreeBFSIterator(Iterator):
    def __init__(self, root: TreeNode):
        self.queue = deque([root])

    def __iter__(self):
        return self

    def __next__(self) -> Any:
        if not self.queue:
            raise StopIteration
        node = self.queue.popleft()
        self.queue.extend(node.children)
        return node.value


if __name__ == "__main__":
    # Build tree
    root = TreeNode("A")
    b = TreeNode("B")
    c = TreeNode("C")
    d = TreeNode("D")
    e = TreeNode("E")
    f = TreeNode("F")
    g = TreeNode("G")

    root.add_child(b)
    root.add_child(c)
    b.add_child(d)
    b.add_child(e)
    c.add_child(f)
    c.add_child(g)

    tree = Tree(root)

    print("Default iteration:")
    for value in tree:
        print(value, end=" ")

    print("\nDFS traversal:")
    for value in tree.dfs_iterator():
        print(value, end=" ")  # A B D E C F G

    print("\nBFS traversal:")
    for value in tree.bfs_iterator():
        print(value, end=" ")  # A B C D E F G
