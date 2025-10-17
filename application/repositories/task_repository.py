from abc import ABC, abstractmethod
from uuid import UUID

from domain.entities.task import Task


class TaskRepository(ABC):
    """Repository abstract interface defined by the application layer"""
    @abstractmethod
    def get(self, task_id: UUID) -> Task:
        """Retrieve a task by its id"""
        pass
    @abstractmethod
    def save(self, task: Task) -> None:
        """Save a task to the repository"""
        pass
    @abstractmethod
    def delete(self, task_id: UUID) -> None:
        """Delete a task by its id"""
        pass

class NotificationService(ABC):
    """Service interface for sending notifications"""
    @abstractmethod
    def notify_task_assigned(self, task_id: UUID) -> None:
        """Notify task assigned to user"""
        pass
    @abstractmethod
    def notify_task_completed(self, task: Task) -> None:
        """Notify task completed"""
        pass