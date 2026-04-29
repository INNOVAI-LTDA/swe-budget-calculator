from pathlib import Path

from app.application.services.item_service import ItemService
from app.infrastructure.sqlite.sqlite_item_repository import SQLiteItemRepository
from app.reporting.markdown_report_renderer import MarkdownReportRenderer
from app.presentation.tui.app import LocalTuiApp


def build_app() -> LocalTuiApp:
    data_dir = Path(".data")
    data_dir.mkdir(exist_ok=True)

    repository = SQLiteItemRepository(data_dir / "app.sqlite3")
    service = ItemService(repository)
    renderer = MarkdownReportRenderer()

    return LocalTuiApp(item_service=service, report_renderer=renderer)
