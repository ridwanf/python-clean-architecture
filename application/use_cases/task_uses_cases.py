
from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from application.common.result import Result, Error
from application.dtos.task_dtos import SetTaskPriorityRequest, TaskResponse
from application.service_ports.notifications import NotificationPort
from domain.exceptions import TaskNotFoundError, ValidationError
from domain.repositories.task_repository import TaskRepository
from domain.value_object import Priority


@dataclass(frozen=True)
class CompleteTaskUseCase:
    """Use case for making a task as complete and notifying stakeholders"""
    task_repository: TaskRepository
    def execute(self,
                task_id: UUID,
                completion_notes: Optional[str]) -> Result:
        try:
            # input validation
            task = self.task_repository.get(task_id)
            task.complete(
                notes=completion_notes
            )
            self.task_repository.save(task)
            # Return simplified task data
            return Result.success({
                "id": str(task_id),
                "status": "completed",
                "completion_data": task.completed_at.isoformat()
            })
        except TaskNotFoundError:
            return Result.failure(Error.not_found("Task", str(task_id)))
        except ValidationError as e:
            return Result.failure(Error.validation_error(str(e)))


@dataclass
class SetTaskPriorityUseCase:
    task_repository: TaskRepository
    notification_service: NotificationPort  # Depends on

    # capability interface
    def execute(self, request: SetTaskPriorityRequest) -> Result:
        try:
            params = request.to_execution_params()

            task = self.task_repository.get(params['task_id'])
            task.priority = params['priority']

            self.task_repository.save(task)

            if task.priority == Priority.HIGH:
                self.notification_service.notify_task_high_priority(task)

            return Result.success(TaskResponse.from_entity(task))
        except ValidationError as e:
            return Result.failure(Error.validation_error(str(e)))