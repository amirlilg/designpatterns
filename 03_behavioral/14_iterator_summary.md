
# Iterator Design Pattern — Summary

## 🧩 Concept

The **Iterator Pattern** provides a standard way to **traverse elements of a collection** without exposing its internal structure.

It separates the **traversal logic** from the **data structure**, allowing multiple independent ways to iterate over the same collection.

---

## 🧠 Key Roles

### 1. Iterable
- Represents a collection that can be traversed.
- Must implement `__iter__()` which returns an iterator.
- In Python, it usually inherits from `collections.abc.Iterable`.

### 2. Iterator
- Object that performs the actual traversal.
- Must implement:
  - `__next__()` → returns next element or raises `StopIteration`
  - `__iter__()` → returns itself
- In Python, it can inherit from `collections.abc.Iterator`.

---

## ⚙️ How Iteration Works in Python

When you run a loop such as:

```
for x in collection:
    ...
```

Python internally does:

```
it = iter(collection)
while True:
    try:
        x = next(it)
    except StopIteration:
        break
```

Therefore, **iteration works automatically** if your object defines these methods properly.

---

## 🏗 Structure of the Pattern

**Main Components:**

| Role | Description |
|------|--------------|
| **Iterable (Aggregate)** | Defines `__iter__()` method returning an iterator |
| **Iterator (Concrete Iterator)** | Defines how to access and move through elements |
| **Client** | Uses the iterator to access elements one at a time |

---

## ✅ Benefits

- Encapsulates iteration logic, separating it from data structure.
- Multiple traversal strategies can coexist (e.g., BFS, DFS, reverse order).
- Hides internal representation of collection.
- Consistent interface for loops and comprehensions.
- Simplifies client code by using `for` loops naturally.

---

## ⚠️ Common Pitfalls

- If a class inherits from `Iterable` but does **not implement** `__iter__()`, Python raises a `TypeError`.
- Iterators are **stateful** — once exhausted, they cannot be reused unless re-created.
- Failing to raise `StopIteration` can cause infinite loops.

---

## 🌍 Real-World Applications

- **Tree and Graph traversal** — implementing DFS, BFS, post-order, or level-order iterators.
- **File systems** — iterating through directories and files.
- **Web crawlers** — breadth/depth traversal of web pages.
- **Database results** — lazy iteration over large query results.
- **Game engines** — scene graph traversal or object updates.

---

## 🧭 Example of a Real Use Case (Conceptual)

A tree or graph can define multiple iterators (DFS and BFS).  
Each iterator encapsulates its own traversal logic while the `Tree` class simply provides accessors like:

```
tree.dfs_iterator()
tree.bfs_iterator()
```

This enables flexible and reusable traversal strategies without changing the `Tree` structure itself.

---

## ✅ Summary Table

| Concept | In Python | Purpose |
|----------|------------|----------|
| **Iterable** | Class implementing `__iter__()` | Returns iterator object |
| **Iterator** | Class implementing `__next__()` | Returns next element |
| **StopIteration** | Raised by iterator | Signals end of iteration |
| **For loop** | Uses `iter()` and `next()` internally | Simplifies traversal |

---

## 💡 Key Takeaways

- The Iterator Pattern **abstracts traversal** from data representation.  
- In Python, it is a **built-in convention**, not just a design pattern.  
- You can define **multiple iterators** for one structure (e.g., DFS, BFS).  
- Always raise `StopIteration` to end iteration cleanly.  
- Optional: define `__iter__()` in collections to support `for x in collection:` syntax.

---

**Iterator Pattern = Separation of “how we traverse” from “what we traverse.”**
