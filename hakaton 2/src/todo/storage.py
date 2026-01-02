from typing import List, Optional
from todo.models import Task

class InMemoryTaskRepository:
    """
    In-memory repository for managing tasks.
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Add a new task to the repository."""
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks from the repository."""
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: str, description: Optional[str] = None) -> bool:
        """Update a task by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                task.title = title
                task.description = description
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def mark_task_complete(self, task_id: int) -> bool:
        """Mark a task as complete by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                task.completed = True
                return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """Mark a task as incomplete by its ID."""
        for task in self._tasks:
            if task.id == task_id:
                task.completed = False
                return True
        return False