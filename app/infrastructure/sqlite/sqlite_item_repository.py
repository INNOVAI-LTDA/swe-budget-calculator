from datetime import datetime
from pathlib import Path
import sqlite3

from app.application.ports.item_repository import ItemRepository
from app.domain.entities.item import Item


class SQLiteItemRepository(ItemRepository):
    def __init__(self, db_path: Path) -> None:
        self._db_path = db_path
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_schema()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._db_path)

    def _ensure_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS items (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    notes TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )

    def add(self, item: Item) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO items (id, title, notes, created_at) VALUES (?, ?, ?, ?)",
                (item.id, item.title, item.notes, item.created_at.isoformat()),
            )

    def list_all(self) -> list[Item]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, title, notes, created_at FROM items ORDER BY created_at ASC"
            ).fetchall()

        return [
            Item(
                id=row[0],
                title=row[1],
                notes=row[2],
                created_at=datetime.fromisoformat(row[3]),
            )
            for row in rows
        ]
