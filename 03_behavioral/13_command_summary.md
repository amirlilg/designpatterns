# Command Design Pattern — Summary

## 🧠 Concept
The **Command pattern** encapsulates a request (an action) as an object, allowing:
- Decoupling between the object that sends a request and the one that performs it.
- Queuing, logging, scheduling, or undo/redo of operations.
- Easy extension by adding new commands without changing existing logic.

---

## 🧩 Structure

```
Client → Invoker → Command → Receiver
```

### Components and Roles

| Component | Description | Example Role |
|------------|--------------|---------------|
| **Client** | Creates command objects and gives them to the invoker. | The main program or user action that sets everything up. |
| **Invoker** | Executes or stores commands. It doesn’t know the details of what they do. | A controller, scheduler, or UI button handler. |
| **Command (interface)** | Declares a common method like `execute()` (and sometimes `undo()`). | Abstract base class `Command`. |
| **Concrete Command** | Implements `execute()` (and optionally `undo()`), calling the receiver’s methods. | `TurnOnCommand`, `AddTextCommand`. |
| **Receiver** | The real object that performs the work. | `Light`, `TextEditor`. |

---

## 🧱 What’s New When Applying the Pattern

| Element | New or Existing | Purpose |
|----------|-----------------|----------|
| **Receiver** | Existing | Does the actual work; no modification needed. |
| **Command Interface** | **New** | Standardizes actions through `execute()`/`undo()`. |
| **Concrete Commands** | **New** | Wrap actual receiver calls into reusable objects. |
| **Invoker** | **New** | Manages when/how commands are run. |
| **Client** | Existing | Creates and connects commands with receivers and invokers. |

---

## ⚙️ Flow Diagram

```
     +---------+        +-----------+        +----------------+        +---------+
     |  Client | -----> |  Invoker  | -----> |   Command(s)   | -----> | Receiver|
     +---------+        +-----------+        +----------------+        +---------+
          |                   |                    |                       |
          | creates           | calls execute()    | calls receiver method |
          | commands          |                    |                       |
          v                   v                    v                       v
  TurnOnCommand(light)   controller.run()     light.turn_on()         (action done)
```

Flow of execution:
```
Client → Invoker → Command → Receiver
```

---

## ✅ Benefits

| Benefit | Explanation |
|----------|-------------|
| **Decoupling** | Invoker doesn’t need to know what actions do or on which object. |
| **Extensibility** | Add new commands without changing existing classes. |
| **Undo/Redo** | Each command can know how to reverse itself. |
| **Queuing & Logging** | Commands can be stored, replayed, or scheduled. |
| **Composite Actions** | Combine commands into macros or complex workflows. |

---

## 🧠 Quick Analogy

| Component | Think of it as… | Analogy |
|------------|-----------------|----------|
| **Receiver** | The worker | A device (light, text editor) |
| **Command** | The instruction | “Turn on the light” |
| **Invoker** | The manager | A remote control or scheduler |
| **Client** | The planner | The person pressing buttons |

---

### 💡 Summary
The Command pattern turns function calls into objects — giving you flexibility to store, undo, and organize actions without tightly coupling the logic of who calls them and who performs them.
