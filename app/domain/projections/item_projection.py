from dataclasses import dataclass


@dataclass(frozen=True)
class ItemProjection:
    id: str
    title: str
    notes: str
    created_at_iso: str
