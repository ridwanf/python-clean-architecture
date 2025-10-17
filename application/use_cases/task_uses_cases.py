
from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from application.common.result import Result, Error
from domain.repositories.task_repository import TaskRepository
from domain.value_object import TaskStatus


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
