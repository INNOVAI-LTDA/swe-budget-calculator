from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Item:
    id: str
    title: str
    notes: str
    created_at: datetime
