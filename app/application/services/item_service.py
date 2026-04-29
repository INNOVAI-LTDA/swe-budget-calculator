from datetime import datetime, timezone
from uuid import uuid4

from app.application.dtos.item_dto import CreateItemDTO, ItemDTO
from app.application.ports.item_repository import ItemRepository
from app.domain.entities.item import Item
from app.domain.policies.title_policy import normalize_title


class ItemService:
    def __init__(self, repository: ItemRepository) -> None:
        self._repository = repository

    def create_item(self, dto: CreateItemDTO) -> ItemDTO:
        item = Item(
            id=str(uuid4()),
            title=normalize_title(dto.title),
            notes=dto.notes.strip(),
            created_at=datetime.now(timezone.utc),
        )
        self._repository.add(item)
        return self._to_dto(item)

    def list_items(self) -> list[ItemDTO]:
        return [self._to_dto(item) for item in self._repository.list_all()]

    @staticmethod
    def _to_dto(item: Item) -> ItemDTO:
        return ItemDTO(
            id=item.id,
            title=item.title,
            notes=item.notes,
            created_at_iso=item.created_at.isoformat(),
        )
