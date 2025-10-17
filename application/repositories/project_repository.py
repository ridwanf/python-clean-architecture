"""
This module defines the repository interface for Project entity persistence.
"""

from abc import ABC, abstractmethod
from uuid import UUID

from application.repositories.base_repository import BaseRepository
from domain.entities.project import Project


class ProjectRepository(BaseRepository, ABC):
    pass