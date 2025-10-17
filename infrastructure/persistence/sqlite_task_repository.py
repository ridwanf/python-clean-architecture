from domain.entities.task import Task
from domain.repositories.task_repository import TaskRepository


class SQLiteTaskRepository(TaskRepository):
    def __init__(self, db_connection):
        self.db_connection = db_connection
    def save(self, task: Task):
        # implementation detail
        pass
    def get(self, task_id: str) -> Task:
        # implementation details
        pass