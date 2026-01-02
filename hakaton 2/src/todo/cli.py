import re
from typing import Optional
from todo.storage import InMemoryTaskRepository
from todo.models import Task

class TodoCLI:
    """
    Command-line interface for the todo application.
    """
    def __init__(self):
        self.repository = InMemoryTaskRepository()
        self.running = True

    def run(self):
        """Run the CLI application."""
        print("Welcome to the Todo Application!")
        print("Type 'help' for available commands or 'exit' to quit.")
        
        while self.running:
            try:
                command = input("> ").strip()
                self.process_command(command)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def process_command(self, command: str):
        """Process a command from the user."""
        if not command:
            return

        parts = command.split(maxsplit=1)
        cmd = parts[0].lower()
        
        if cmd == "exit":
            self.handle_exit()
        elif cmd == "help":
            self.handle_help()
        elif cmd == "add":
            self.handle_add(parts[1] if len(parts) > 1 else "")
        elif cmd == "view":
            self.handle_view()
        elif cmd == "update":
            self.handle_update(parts[1] if len(parts) > 1 else "")
        elif cmd == "delete":
            self.handle_delete(parts[1] if len(parts) > 1 else "")
        elif cmd == "complete":
            self.handle_complete(parts[1] if len(parts) > 1 else "")
        else:
            print(f"Unknown command: {cmd}. Type 'help' for available commands.")

    def handle_exit(self):
        """Handle the exit command."""
        self.running = False
        print("Goodbye!")

    def handle_help(self):
        """Handle the help command."""
        help_text = """
Available commands:
  add "title" "optional description"    - Add a new task
  view                                 - View all tasks
  update id "title" "optional description" - Update a task
  delete id                            - Delete a task
  complete id                          - Mark a task as complete
  help                                 - Show this help message
  exit                                 - Exit the application
        """
        print(help_text)

    def handle_add(self, args: str):
        """Handle the add command."""
        title, description = self._parse_title_and_description(args)
        if not title:
            print("Error: Title is required. Usage: add \"title\" \"optional description\"")
            return
            
        task = self.repository.add_task(title, description)
        print(f"Added task #{task.id}: {task.title}")

    def handle_view(self):
        """Handle the view command."""
        tasks = self.repository.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return

        print("\nYour tasks:")
        for task in tasks:
            status = "✅" if task.completed else "⬜"
            description = f" - {task.description}" if task.description else ""
            print(f"{task.id}. [{status}] {task.title}{description}")
        print()

    def handle_update(self, args: str):
        """Handle the update command."""
        parts = self._parse_args(args, 3)  # id, title, optional description
        if len(parts) < 2:
            print("Error: Usage: update id \"title\" \"optional description\"")
            return

        try:
            task_id = int(parts[0])
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        title = parts[1]
        description = parts[2] if len(parts) > 2 else None

        if self.repository.update_task(task_id, title, description):
            print(f"Updated task #{task_id}")
        else:
            print(f"Task with ID {task_id} not found.")

    def handle_delete(self, args: str):
        """Handle the delete command."""
        task_id_str = args.strip()
        if not task_id_str:
            print("Error: Usage: delete id")
            return

        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        if self.repository.delete_task(task_id):
            print(f"Deleted task #{task_id}")
        else:
            print(f"Task with ID {task_id} not found.")

    def handle_complete(self, args: str):
        """Handle the complete command."""
        task_id_str = args.strip()
        if not task_id_str:
            print("Error: Usage: complete id")
            return

        try:
            task_id = int(task_id_str)
        except ValueError:
            print("Error: Task ID must be a number.")
            return

        task = self.repository.get_task_by_id(task_id)
        if task is None:
            print(f"Task with ID {task_id} not found.")
            return

        if task.completed:
            # Mark as incomplete
            self.repository.mark_task_incomplete(task_id)
            print(f"Marked task #{task_id} as incomplete: {task.title}")
        else:
            # Mark as complete
            self.repository.mark_task_complete(task_id)
            print(f"Marked task #{task_id} as complete: {task.title}")

    def _parse_title_and_description(self, args: str):
        """Parse title and description from command arguments."""
        # Match quoted strings, handling escaped quotes
        matches = re.findall(r'"([^"]*(?:""[^"]*)*)"', args)
        if len(matches) == 0:
            return args.strip(), None
        elif len(matches) == 1:
            return matches[0].replace('""', '"'), None
        else:
            return matches[0].replace('""', '"'), matches[1].replace('""', '"')

    def _parse_args(self, args: str, expected_count: int):
        """Parse command arguments, handling quoted strings."""
        # Match quoted strings, handling escaped quotes
        matches = re.findall(r'"([^"]*(?:""[^"]*)*)"', args)
        if not matches:
            return args.split()
        
        # Replace quoted parts with placeholders to parse unquoted parts
        parts = []
        remaining = args
        for match in matches:
            # Find the quoted part in the remaining string
            quoted = f'"{match}"'
            pos = remaining.find(quoted)
            if pos != -1:
                # Add any unquoted part before this quote
                before = remaining[:pos].strip()
                if before:
                    parts.extend(before.split())
                
                # Add the quoted part
                parts.append(match.replace('""', '"'))
                
                # Update remaining string
                remaining = remaining[pos + len(quoted):].strip()
        
        # Add any remaining unquoted parts
        if remaining:
            parts.extend(remaining.split())
        
        return parts