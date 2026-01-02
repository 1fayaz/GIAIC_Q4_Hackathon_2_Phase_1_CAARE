# Data Model: In-Memory Console-Based Todo Application (Phase I)

## Task Entity

### Definition
The Task entity represents a single todo item with the following attributes:

```python
from dataclasses import dataclass
from enum import Enum

class TaskStatus(Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    status: TaskStatus = TaskStatus.PENDING
```

### Fields
- **id**: Unique identifier for the task (auto-incremented integer)
- **title**: Required string representing the task name/description
- **description**: Optional string with additional details about the task
- **status**: Task status, either "Pending" or "Completed" (default: "Pending")

### Validation Rules
- **title**: Required field, must not be empty or whitespace-only
- **id**: Must be unique across all tasks, auto-generated
- **status**: Must be one of the allowed values (Pending, Completed)

### State Transitions
- Tasks start with status "Pending"
- Tasks can transition from "Pending" to "Completed"
- Tasks cannot transition from "Completed" back to "Pending" (based on requirement FR-007)

## In-Memory Storage

### Structure
Tasks will be stored in a Python list:
```python
tasks: List[Task] = []
```

### ID Generation
- Global counter starts at 1
- Counter increments with each new task
- Counter is initialized to max existing ID + 1 if loading from existing data (though Phase I has no persistence)

### Operations
- **Add**: Append new Task to the list
- **Find**: Search by ID (linear search acceptable for Phase I)
- **Update**: Find by ID and modify attributes
- **Delete**: Remove by ID
- **List**: Return all tasks in the list