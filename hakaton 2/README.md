# Todo Application

A console-based todo application built with Python 3.13+.

## Setup

To set up the project, you'll need to have `uv` installed. If you don't have it, install it first:

```bash
pip install uv
```

Then, to set up the project:

```bash
uv sync
```

## Running the Application

To run the application:

```bash
uv run python src/main.py
```

## Usage

The application supports the following commands:

- `add "task title" "optional description"` - Add a new task
- `view` - View all tasks
- `update <id> "new title" "optional new description"` - Update a task
- `delete <id>` - Delete a task
- `complete <id>` - Mark a task as complete
- `help` - Show available commands
- `exit` - Exit the application

Example usage:

```bash
# Add a task
uv run python src/main.py
> add "Buy groceries" "Milk, bread, eggs"

# View tasks
> view

# Mark task 1 as complete
> complete 1

# Update task 1
> update 1 "Buy groceries and cook dinner" "Milk, bread, eggs, chicken"

# Delete task 1
> delete 1
```