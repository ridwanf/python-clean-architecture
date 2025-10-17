from dataclasses import dataclass
from typing import Optional
from uuid import UUID

from application.common.result import Result, Error
from application.dtos.project_dtos import CompleteProjectResponse
from application.repositories.project_repository import ProjectRepository
from application.repositories.task_repository import TaskRepository, NotificationService
from domain.exceptions import ProjectNotFoundError, ValidationError


@dataclass
class CompleteProjectUseCase:
    project_repository: ProjectRepository
    task_repository: TaskRepository
    notification_service: NotificationService
    def execute(self,project_id: UUID,completion_notes: Optional[str] = None) -> Result:
        try:
            # validate project exists
            project  = self.project_repository.get(project_id)
            # complete all outstanding tasks
            for task in project.incomplete_tasks:
                task.complete()
                self.task_repository.save(task)
                self.notification_service.notify_task_completed(task)
            # complete the project itself
            project.mark_complete(completion_notes=completion_notes)
            self.project_repository.save(project)
            # using CompleteProjectResponse vs handbuilt dict
            response = CompleteProjectResponse.from_entity(project)

            return Result.success(response)
        except ProjectNotFoundError:
            return Result.failure(Error.not_found(
                "Project", str(project_id)))
        except ValidationError as e:
            return Result.failure(Error.validation_error(str(e)))