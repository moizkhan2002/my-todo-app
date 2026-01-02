import pytest
import sys
import os
from io import StringIO
from unittest.mock import patch, MagicMock

# Add src directory to Python path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo.cli import TodoCLI


def test_cli_initialization():
    """Test CLI initialization."""
    cli = TodoCLI()
    assert cli.repository is not None
    assert cli.running is True


@patch('builtins.input', side_effect=['exit'])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_exit_command(mock_stdout, mock_input):
    """Test CLI exit command."""
    cli = TodoCLI()
    cli.run()
    assert cli.running is False


@patch('builtins.input', side_effect=['help', 'exit'])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_help_command(mock_stdout, mock_input):
    """Test CLI help command."""
    cli = TodoCLI()
    cli.run()
    output = mock_stdout.getvalue()
    assert 'Available commands:' in output
    assert 'add' in output
    assert 'view' in output
    assert 'update' in output
    assert 'delete' in output
    assert 'complete' in output


@patch('builtins.input', side_effect=['add "Test task" "Test description"', 'view', 'exit'])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_add_and_view_commands(mock_stdout, mock_input):
    """Test CLI add and view commands."""
    cli = TodoCLI()
    cli.run()
    output = mock_stdout.getvalue()
    
    # Check that task was added
    assert 'Added task #1: Test task' in output
    
    # Check that task is displayed in view
    assert '1. [⬜] Test task - Test description' in output


@patch('builtins.input', side_effect=[
    'add "Task 1"', 
    'add "Task 2" "Description 2"', 
    'view', 
    'exit'
])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_multiple_tasks(mock_stdout, mock_input):
    """Test CLI with multiple tasks."""
    cli = TodoCLI()
    cli.run()
    output = mock_stdout.getvalue()
    
    # Check that tasks were added
    assert 'Added task #1: Task 1' in output
    assert 'Added task #2: Task 2' in output
    
    # Check that both tasks are displayed
    assert '1. [⬜] Task 1' in output
    assert '2. [⬜] Task 2 - Description 2' in output


@patch('builtins.input', side_effect=[
    'add "Original task" "Original description"', 
    'update 1 "Updated task" "Updated description"', 
    'view', 
    'exit'
])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_update_command(mock_stdout, mock_input):
    """Test CLI update command."""
    cli = TodoCLI()
    cli.run()
    output = mock_stdout.getvalue()
    
    # Check that task was added
    assert 'Added task #1: Original task' in output
    
    # Check that task was updated
    assert 'Updated task #1' in output
    
    # Check that updated task is displayed
    assert '1. [⬜] Updated task - Updated description' in output


@patch('builtins.input', side_effect=[
    'add "Task to delete"', 
    'view', 
    'delete 1', 
    'view', 
    'exit'
])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_delete_command(mock_stdout, mock_input):
    """Test CLI delete command."""
    cli = TodoCLI()
    cli.run()
    output = mock_stdout.getvalue()
    
    # Check that task was added and is visible
    assert 'Added task #1: Task to delete' in output
    assert '1. [⬜] Task to delete' in output
    
    # Check that task was deleted
    assert 'Deleted task #1' in output
    
    # Check that task is no longer visible
    # Get the last occurrence of 'Your tasks:' to see final state
    parts = output.split('Your tasks:')
    final_tasks = parts[-1] if len(parts) > 1 else ""
    assert 'No tasks found.' in final_tasks


@patch('builtins.input', side_effect=[
    'add "Task to complete"', 
    'view', 
    'complete 1', 
    'view', 
    'exit'
])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_complete_command(mock_stdout, mock_input):
    """Test CLI complete command."""
    cli = TodoCLI()
    cli.run()
    output = mock_stdout.getvalue()
    
    # Check that task was added and is incomplete
    assert 'Added task #1: Task to complete' in output
    
    # Initially incomplete
    assert '1. [⬜] Task to complete' in output
    
    # Check that task was marked complete
    assert 'Marked task #1 as complete: Task to complete' in output
    
    # Now complete
    # Find the last view output to see final state
    view_outputs = output.split('> view')
    if len(view_outputs) > 1:
        last_view = view_outputs[-1]
        assert '1. [✅] Task to complete' in last_view


@patch('builtins.input', side_effect=['invalid_command', 'exit'])
@patch('sys.stdout', new_callable=StringIO)
def test_cli_invalid_command(mock_stdout, mock_input):
    """Test CLI with invalid command."""
    cli = TodoCLI()
    cli.run()
    output = mock_stdout.getvalue()
    assert 'Unknown command: invalid_command' in output