from app.application.dtos.item_dto import ItemDTO
from app.reporting.markdown_report_renderer import MarkdownReportRenderer


def test_render_items_is_deterministic() -> None:
    item = ItemDTO(
        id="1",
        title="Title",
        notes="Notes",
        created_at_iso="2026-01-01T00:00:00+00:00",
    )
    renderer = MarkdownReportRenderer()
    assert renderer.render_items([item]) == renderer.render_items([item])
