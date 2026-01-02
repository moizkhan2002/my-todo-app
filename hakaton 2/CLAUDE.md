# CLAUDE Instructions for Todo Application

## Overview
This document provides step-by-step instructions for generating or refining code for the console-based todo application.

## Project Structure
```
/todo-app/
├── constitution.md
├── specs/
│   ├── v0.1-initial-requirements.md
│   └── cli-interface-v1.md
├── src/
│   ├── main.py          # Entry point
│   └── todo/
│       ├── __init__.py
│       ├── models.py    # Task dataclass
│       ├── storage.py   # InMemoryTaskRepository
│       └── cli.py       # Command parsing & dispatch
├── tests/
├── pyproject.toml
├── README.md
└── CLAUDE.md
```

## Code Generation Steps

### 1. Models
- Create a `Task` dataclass with `id`, `title`, `description`, and `completed` fields
- Use `typing.Optional` for the description field
- Ensure the `completed` field defaults to `False`

### 2. Storage
- Implement `InMemoryTaskRepository` class
- Use a list to store tasks in memory
- Implement methods for all required operations:
  - `add_task(title, description)`
  - `get_all_tasks()`
  - `get_task_by_id(task_id)`
  - `update_task(task_id, title, description)`
  - `delete_task(task_id)`
  - `mark_task_complete(task_id)`
  - `mark_task_incomplete(task_id)`

### 3. CLI
- Implement `TodoCLI` class to handle user input
- Parse commands and arguments
- Handle all required operations (add, view, update, delete, complete)
- Format output appropriately for each command
- Include error handling for invalid inputs

### 4. Main
- Create a simple entry point that initializes and runs the CLI

## Refinement Guidelines
- Follow clean code principles (SOLID where applicable)
- Maintain meaningful naming conventions
- Ensure single responsibility per function/class
- Preserve in-memory storage requirement (no file I/O)
- Preserve console-only interface (no GUI)
- Maintain Python 3.13+ requirement
- Keep dependencies limited to Python standard library