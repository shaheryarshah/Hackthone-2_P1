"""
Data models for Todo CRUD application
"""


class Todo:
    """
    Represents a single task item.

    Attributes:
        id (int): Unique sequential identifier
        title (str): Brief description of the task
        description (str): Detailed information about the task
        completed (bool): Indicates if task is finished
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Todo object.

        Args:
            id: Unique sequential integer identifier
            title: Task title (required)
            description: Task details (optional, defaults to empty string)
            completed: Completion status (defaults to False)
        """
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
