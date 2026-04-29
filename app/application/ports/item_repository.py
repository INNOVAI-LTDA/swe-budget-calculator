from abc import ABC, abstractmethod

from app.domain.entities.item import Item


class ItemRepository(ABC):
    @abstractmethod
    def add(self, item: Item) -> None:
        raise NotImplementedError

    @abstractmethod
    def list_all(self) -> list[Item]:
        raise NotImplementedError
