"""
Business logic for Todo CRUD operations
"""

from src.models import Todo


class TodoManager:
    """
    Manages todo items with in-memory storage.

    Attributes:
        _todos (list): List of Todo objects
        _next_id (int): Counter for generating unique sequential IDs
    """

    def __init__(self):
        """Initialize TodoManager with empty task list and ID counter starting at 1."""
        self._todos = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> tuple[bool, str]:
        """
        Create a new task with title and description.

        Args:
            title: Task title (required)
            description: Task details (optional)

        Returns:
            Tuple of (success: bool, message: str)
            - (True, "Task created with ID {id}") on success
            - (False, "Title cannot be empty") if title is empty/whitespace

        Validation:
            - Title MUST NOT be empty or whitespace-only after stripping
            - Description MAY be empty (optional field)
        """
        # Strip whitespace from title and validate
        title = title.strip()
        if not title:
            return (False, "Title cannot be empty")

        # Create Todo with next available ID
        todo = Todo(
            id=self._next_id,
            title=title,
            description=description,
            completed=False
        )

        # Add to list and increment ID counter
        self._todos.append(todo)
        task_id = self._next_id
        self._next_id += 1

        return (True, f"Task created with ID {task_id}")

    def list_tasks(self) -> list:
        """
        Get all tasks.

        Returns:
            List of all Todo objects in storage

        Note:
            Returns empty list if no tasks exist
        """
        return self._todos

    def _find_task_by_id(self, task_id: int):
        """
        Find a task by its ID.

        Args:
            task_id: The ID to search for

        Returns:
            Todo object if found, None otherwise
        """
        for task in self._todos:
            if task.id == task_id:
                return task
        return None

    def mark_complete(self, task_id: int) -> tuple[bool, str]:
        """
        Mark a task as completed.

        Args:
            task_id: ID of the task to mark complete

        Returns:
            Tuple of (success: bool, message: str)
            - (True, "Task {id} marked as complete") on success
            - (False, "Task ID {id} not found") if ID doesn't exist
        """
        task = self._find_task_by_id(task_id)

        if task is None:
            return (False, f"Task ID {task_id} not found")

        task.completed = True
        return (True, f"Task {task_id} marked as complete")

    def update_task(self, task_id: int, new_title: str = None, new_description: str = None) -> tuple[bool, str]:
        """
        Update a task's title and/or description.

        Args:
            task_id: ID of the task to update
            new_title: New title (None to keep current)
            new_description: New description (None to keep current)

        Returns:
            Tuple of (success: bool, message: str)
            - (True, "Task {id} updated successfully") on success
            - (False, "Task ID {id} not found") if ID doesn't exist
            - (False, "Title cannot be empty") if new_title is empty/whitespace

        Validation:
            - If new_title provided, it MUST NOT be empty after stripping
            - If new_description provided, it can be empty (optional field)
        """
        task = self._find_task_by_id(task_id)

        if task is None:
            return (False, f"Task ID {task_id} not found")

        # Update title if provided
        if new_title is not None:
            new_title = new_title.strip()
            if not new_title:
                return (False, "Title cannot be empty")
            task.title = new_title

        # Update description if provided
        if new_description is not None:
            task.description = new_description

        return (True, f"Task {task_id} updated successfully")

    def delete_task(self, task_id: int) -> tuple[bool, str]:
        """
        Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            Tuple of (success: bool, message: str)
            - (True, "Task {id} deleted successfully") on success
            - (False, "Task ID {id} not found") if ID doesn't exist
        """
        task = self._find_task_by_id(task_id)

        if task is None:
            return (False, f"Task ID {task_id} not found")

        self._todos.remove(task)
        return (True, f"Task {task_id} deleted successfully")
