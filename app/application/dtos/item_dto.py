from dataclasses import dataclass


@dataclass(frozen=True)
class CreateItemDTO:
    title: str
    notes: str = ""


@dataclass(frozen=True)
class ItemDTO:
    id: str
    title: str
    notes: str
    created_at_iso: str
