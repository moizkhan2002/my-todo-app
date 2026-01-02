import pytest
import sys
import os
# Add src directory to Python path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo.storage import InMemoryTaskRepository
from todo.models import Task


def test_add_task():
    """Test adding a task to the repository."""
    repo = InMemoryTaskRepository()
    task = repo.add_task("Test task", "Test description")
    
    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False
    
    # Check that the task is stored
    stored_tasks = repo.get_all_tasks()
    assert len(stored_tasks) == 1
    assert stored_tasks[0] == task


def test_add_multiple_tasks():
    """Test adding multiple tasks with auto-incrementing IDs."""
    repo = InMemoryTaskRepository()
    
    task1 = repo.add_task("First task")
    task2 = repo.add_task("Second task", "Second description")
    
    assert task1.id == 1
    assert task2.id == 2
    
    stored_tasks = repo.get_all_tasks()
    assert len(stored_tasks) == 2


def test_get_all_tasks():
    """Test retrieving all tasks."""
    repo = InMemoryTaskRepository()
    
    # Initially empty
    assert len(repo.get_all_tasks()) == 0
    
    # Add tasks
    repo.add_task("Task 1")
    repo.add_task("Task 2", "Description 2")
    
    tasks = repo.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"


def test_get_task_by_id():
    """Test retrieving a task by its ID."""
    repo = InMemoryTaskRepository()
    
    # Add a task
    task = repo.add_task("Test task", "Test description")
    task_id = task.id
    
    # Retrieve by ID
    retrieved_task = repo.get_task_by_id(task_id)
    assert retrieved_task is not None
    assert retrieved_task.id == task_id
    assert retrieved_task.title == "Test task"
    assert retrieved_task.description == "Test description"
    
    # Try to retrieve non-existent task
    non_existent = repo.get_task_by_id(999)
    assert non_existent is None


def test_update_task():
    """Test updating a task."""
    repo = InMemoryTaskRepository()
    
    # Add a task
    task = repo.add_task("Original title", "Original description")
    task_id = task.id
    
    # Update the task
    success = repo.update_task(task_id, "Updated title", "Updated description")
    assert success is True
    
    # Verify the update
    updated_task = repo.get_task_by_id(task_id)
    assert updated_task is not None
    assert updated_task.title == "Updated title"
    assert updated_task.description == "Updated description"
    
    # Try to update non-existent task
    success = repo.update_task(999, "New title", "New description")
    assert success is False


def test_delete_task():
    """Test deleting a task."""
    repo = InMemoryTaskRepository()
    
    # Add tasks
    task1 = repo.add_task("Task 1")
    task2 = repo.add_task("Task 2")
    
    # Verify both tasks exist
    assert len(repo.get_all_tasks()) == 2
    
    # Delete one task
    success = repo.delete_task(task1.id)
    assert success is True
    
    # Verify only one task remains
    tasks = repo.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == task2.id
    
    # Try to delete non-existent task
    success = repo.delete_task(999)
    assert success is False


def test_mark_task_complete():
    """Test marking a task as complete."""
    repo = InMemoryTaskRepository()
    
    # Add a task
    task = repo.add_task("Test task")
    task_id = task.id
    
    # Verify initial state
    assert task.completed is False
    
    # Mark as complete
    success = repo.mark_task_complete(task_id)
    assert success is True
    
    # Verify updated state
    updated_task = repo.get_task_by_id(task_id)
    assert updated_task is not None
    assert updated_task.completed is True
    
    # Try to mark non-existent task as complete
    success = repo.mark_task_complete(999)
    assert success is False


def test_mark_task_incomplete():
    """Test marking a task as incomplete."""
    repo = InMemoryTaskRepository()
    
    # Add a task and mark as complete
    task = repo.add_task("Test task")
    task_id = task.id
    repo.mark_task_complete(task_id)
    
    # Verify it's complete
    task = repo.get_task_by_id(task_id)
    assert task is not None
    assert task.completed is True
    
    # Mark as incomplete
    success = repo.mark_task_incomplete(task_id)
    assert success is True
    
    # Verify updated state
    updated_task = repo.get_task_by_id(task_id)
    assert updated_task is not None
    assert updated_task.completed is False
    
    # Try to mark non-existent task as incomplete
    success = repo.mark_task_incomplete(999)
    assert success is False