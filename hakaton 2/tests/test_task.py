import pytest
from src.todo.models import Task


def test_task_creation():
    """Test creating a task with minimal parameters."""
    task = Task(id=1, title="Test task")
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description is None
    assert task.completed is False


def test_task_creation_with_description():
    """Test creating a task with description."""
    task = Task(id=1, title="Test task", description="Test description")
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False


def test_task_creation_completed():
    """Test creating a task with completed status."""
    task = Task(id=1, title="Test task", completed=True)
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description is None
    assert task.completed is True


def test_task_modification():
    """Test modifying task properties."""
    task = Task(id=1, title="Test task", description="Original description", completed=False)
    
    task.title = "Updated title"
    task.description = "Updated description"
    task.completed = True
    
    assert task.title == "Updated title"
    assert task.description == "Updated description"
    assert task.completed is True