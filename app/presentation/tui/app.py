from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Button, Footer, Header, Input, Static, TextArea

from app.application.dtos.item_dto import CreateItemDTO
from app.application.services.item_service import ItemService
from app.reporting.markdown_report_renderer import MarkdownReportRenderer


class LocalTuiApp(App):
    CSS = """
    Screen { padding: 1; }
    #status { margin-top: 1; }
    """

    def __init__(self, item_service: ItemService, report_renderer: MarkdownReportRenderer) -> None:
        super().__init__()
        self._item_service = item_service
        self._report_renderer = report_renderer

    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical():
            yield Static("Local TUI App Template")
            yield Input(placeholder="Title", id="title")
            yield TextArea("", id="notes")
            yield Button("Create item", id="create")
            yield Button("Export Markdown preview", id="export")
            yield Static("", id="status")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        status = self.query_one("#status", Static)

        if event.button.id == "create":
            title = self.query_one("#title", Input).value
            notes = self.query_one("#notes", TextArea).text
            try:
                item = self._item_service.create_item(CreateItemDTO(title=title, notes=notes))
                status.update(f"Created: {item.title}")
            except Exception as exc:
                status.update(f"Error: {exc}")

        elif event.button.id == "export":
            markdown = self._report_renderer.render_items(self._item_service.list_items())
            status.update(markdown[:1000])
