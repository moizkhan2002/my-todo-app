from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    """
    Represents a todo task.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False