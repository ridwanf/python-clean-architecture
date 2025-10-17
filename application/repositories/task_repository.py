from abc import ABC, abstractmethod
from uuid import UUID

from application.repositories.base_repository import BaseRepository
from domain.entities.task import Task


class TaskRepository(BaseRepository[Task], ABC):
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