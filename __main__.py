from datetime import datetime, timezone, timedelta

from domain.entities.project import Project
from domain.entities.task import Task
from domain.value_object import Deadline, Priority, TaskStatus


class Main:
    # task = Task(
    #     title="Complete Project Proposal",
    #     description="Draft and review the new client project",
    #     due_date=Deadline(datetime.now(timezone.utc) + timedelta(days=7)),
    #     priority=Priority.HIGH,
    # )
    #
    # task.start()
    # print(task.status)
    #
    # task.complete()
    # print(task.status)
    #
    # try:
    #     task.start()
    # except ValueError as e:
    #     print(str(e))
    #
    # print(task.is_overdue())
    # # Using string (problematic)
    # task = Task("complete project", "The Important Project")
    # task.status = "Finished"
    # print(task.status)
    #
    # # Using TaskStatus enum (robust)
    # task = Task("Complete project", "The important project")
    # task.status = TaskStatus.DONE  # Type-safe
    # print(task.status == TaskStatus.DONE)  # True, no case is

    # Project usage
    project = Project("Website Redesign")
    task1 = Task(
        title="Design homepage",
        description="Create new homepage layout",
        due_date=Deadline(datetime(2025, 12, 31, tzinfo=timezone.utc)),
        priority=Priority.HIGH,
    )
    task2 = Task(
        title="Implement login",
        description="Add user authentication",
        due_date=Deadline(datetime(2025, 11, 30, tzinfo=timezone.utc)),
        priority=Priority.MEDIUM,
    )
    project.add_task(task1)
    project.add_task(task2)
    print(f"Project: {project.name}")
    print(f"Number of tasks: {len(project.tasks)}")
    print(f"First task: {project.tasks[0].title}")

