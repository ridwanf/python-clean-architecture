from abc import ABC, abstractmethod
from uuid import UUID

from domain.entities.task import Task

class TaskRepository(ABC):
    @abstractmethod
    def save(self, task: Task):
        pass
    @abstractmethod
    def get(self, task_id: UUID) -> Task:
        pass