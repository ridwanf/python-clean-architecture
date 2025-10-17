from abc import abstractmethod, ABC
from typing import TypeVar, Generic
from uuid import UUID

T = TypeVar("T")
class BaseRepository(Generic[T], ABC):
    @abstractmethod
    def get(self, id: UUID) -> T:
        pass

    @abstractmethod
    def save(self, item: T) -> None:
        pass

    @abstractmethod
    def delete(self, id: UUID) -> None:
        pass